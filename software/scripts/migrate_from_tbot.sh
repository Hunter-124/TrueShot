#!/usr/bin/env bash
# One-time move of a gun set up under the project's old name, TBOT (~/TBOT/software, ~/tbot-venv,
# tbot-*.service, /etc/tbot, /usr/local/bin/tbotctl), to TrueShot. Run it as pi on the gun, from the NEW tree:
#
#   ~/TrueShot/software/scripts/migrate_from_tbot.sh             move over (the services keep their boot state)
#   ~/TrueShot/software/scripts/migrate_from_tbot.sh --hostname  also rename the Pi to trueshot (trueshot.local)
#   ~/TrueShot/software/scripts/migrate_from_tbot.sh --rollback  back to the TBOT services, as they were
#   ~/TrueShot/software/scripts/migrate_from_tbot.sh --cleanup   later, after a good day on TrueShot: delete the
#                                                                TBOT tree, venv, units and /etc/tbot (asks first)
#
# Nothing of the old install is changed or deleted before --cleanup, so --rollback always works: the old tree,
# venv and /etc/tbot/boot-mode stay where they are, only their services are disabled. Recorded presses (sessions/,
# snaps/) are HARD-LINKED into the new tree (no second copy on the SD card); calibration and config are copied.
# The pipeline is not started here: reboot afterwards, which is the power-up path the gun has to get right.
set -euo pipefail

old=$HOME/TBOT/software
new="$(cd -- "$(dirname -- "$(readlink -f -- "${BASH_SOURCE[0]}")")/.." && pwd)"
state=/etc/trueshot/migrated-from-tbot
units=(run console camera)
cfg=/boot/firmware/config.txt
[[ -f $cfg ]] || cfg=/boot/config.txt

die() { echo "migrate: $*" >&2; exit 1; }
say() { printf '==> %s\n' "$*"; }
[[ $EUID -ne 0 ]] || die "run as pi, not root (it uses sudo where it must)"
[[ -d $new/trueshot && -x $new/scripts/trueshotctl ]] || die "$new is not a TrueShot software tree"

markers_to() {  # the config.txt block written by pi_setup.sh: old/new marker names
    local from=$1 to=$2
    sudo sed -i -e "s/^# --- $from ---\$/# --- $to ---/" -e "s/^# --- end $from ---\$/# --- end $to ---/" \
        -e "s/^#$from# /#$to# /" "$cfg"
    [[ ! -e $cfg.$from-backup || -e $cfg.$to-backup ]] || sudo mv "$cfg.$from-backup" "$cfg.$to-backup"
    [[ ! -e /etc/modules-load.d/$from-i2c-dev.conf ]] ||
        sudo mv "/etc/modules-load.d/$from-i2c-dev.conf" "/etc/modules-load.d/$to-i2c-dev.conf"
}

case ${1:-} in
"" | --hostname)
    [[ -d $old ]] || die "no $old: nothing to migrate"
    [[ ! -e $state ]] || die "already migrated ($state); --rollback first to do it again"
    # the files as a Windows checkout sends them: LF line endings, scripts executable
    find "$new/trueshot" "$new/scripts" "$new/pi" "$new/config" "$new/tests" -type f \
        \( -name '*.py' -o -name '*.toml' -o -name '*.sh' -o -name '*.service' -o -name '*.c' \) \
        -exec sed -i 's/\r$//' {} +
    sed -i 's/\r$//' "$new/scripts/trueshotctl"
    chmod +x "$new"/scripts/*

    declare -A was
    for u in "${units[@]}"; do was[$u]=$(systemctl is-enabled "tbot-$u.service" 2>/dev/null || true); done
    boot_mode=$(tr -d '[:space:]' < /etc/tbot/boot-mode 2>/dev/null || echo dry)
    say "TBOT services: run ${was[run]}, console ${was[console]}, camera ${was[camera]}; power-up mode $boot_mode"

    say "stopping the TBOT services"
    sudo systemctl stop tbot-run.service tbot-camera.service tbot-console.service 2>/dev/null || true

    say "per-rig data from $old"
    mkdir -p "$new/config"
    [[ ! -f $old/config/local.toml || -e $new/config/local.toml ]] || cp -a "$old/config/local.toml" "$new/config/"
    for d in calib calib_runs runs logs; do
        [[ ! -d $old/$d ]] || { mkdir -p "$new/$d"; cp -a -n "$old/$d/." "$new/$d/"; }
    done
    [[ ! -d $old/calib_data ]] || cp -a -n "$old/calib_data/." "$new/calib_data/"
    for d in sessions snaps; do  # hard links: the same files, no extra space
        [[ ! -d $old/$d ]] || { mkdir -p "$new/$d"; cp -a -l -n "$old/$d/." "$new/$d/"; }
    done

    say "config.txt block, its backup and the i2c-dev file: tbot -> trueshot names"
    markers_to tbot trueshot

    say "pi_setup.sh: ~/trueshot-venv, editable install, native kernel"
    sudo "$new/scripts/pi_setup.sh"

    say "power-up mode: $boot_mode"
    sudo mkdir -p /etc/trueshot
    echo "$boot_mode" | sudo tee /etc/trueshot/boot-mode > /dev/null
    printf 'run=%s\nconsole=%s\ncamera=%s\n' "${was[run]}" "${was[console]}" "${was[camera]}" | sudo tee "$state" > /dev/null

    say "services: tbot-* disabled, trueshot-* installed"
    sudo systemctl disable tbot-run.service tbot-camera.service tbot-console.service 2>/dev/null || true
    "$new/scripts/trueshotctl" install  # trueshot-*.service, /usr/local/bin/trueshotctl, console on and started
    [[ ${was[run]} != enabled ]] || sudo systemctl enable trueshot-run.service
    [[ ${was[camera]} != enabled ]] || sudo systemctl enable trueshot-camera.service
    [[ ${was[console]} == enabled ]] || sudo systemctl disable --now trueshot-console.service
    # the old command keeps working (muscle memory, notes): it now drives the TrueShot services
    sudo ln -sfn "$new/scripts/trueshotctl" /usr/local/bin/tbotctl

    if [[ ${1:-} == --hostname ]]; then
        say "hostname: $(hostname) -> trueshot"
        # cloud-init set the name at first boot (pi/boot/user-data) and would put it back at the next one
        echo "preserve_hostname: true" | sudo tee /etc/cloud/cloud.cfg.d/99-trueshot-hostname.cfg > /dev/null
        sudo sed -i "s/\b$(hostname)\b/trueshot/g" /etc/hosts
        sudo hostnamectl set-hostname trueshot
    fi
    sync
    echo
    echo "Migrated. The gun comes up in: $(cat /etc/trueshot/boot-mode) (run service $(systemctl is-enabled trueshot-run.service))."
    echo "Now: sudo reboot, wait ~60 s, then: trueshotctl status"
    echo "Back to TBOT: $new/scripts/migrate_from_tbot.sh --rollback"
    ;;
--rollback)
    [[ -e $state ]] || die "no $state: not migrated by this script"
    declare -A was
    while IFS='=' read -r k v; do was[$k]=$v; done < "$state"
    say "trueshot-* services off, tbot-* back as they were (run ${was[run]}, console ${was[console]}, camera ${was[camera]})"
    sudo systemctl disable --now trueshot-run.service trueshot-camera.service trueshot-console.service 2>/dev/null || true
    for u in "${units[@]}"; do
        [[ ${was[$u]} != enabled ]] || sudo systemctl enable "tbot-$u.service"
    done
    [[ ${was[console]} != enabled ]] || sudo systemctl start tbot-console.service
    sudo ln -sfn "$old/scripts/tbotctl" /usr/local/bin/tbotctl
    sudo rm -f /usr/local/bin/trueshotctl
    # presses recorded under TrueShot go back too (hard links again)
    [[ ! -d $new/sessions ]] || cp -a -l -n "$new/sessions/." "$old/sessions/"
    markers_to trueshot tbot
    sudo rm -f "$state"
    sync
    echo "Rolled back: /etc/tbot/boot-mode says $(cat /etc/tbot/boot-mode 2>/dev/null || echo dry). sudo reboot, then: tbotctl status"
    ;;
--cleanup)
    [[ -e $state ]] || die "not migrated (no $state)"
    [[ $(systemctl is-enabled trueshot-console.service 2>/dev/null) == enabled ||
        $(systemctl is-enabled trueshot-run.service 2>/dev/null) == enabled ]] || die "no trueshot service enabled"
    echo "This deletes $HOME/TBOT, $HOME/tbot-venv, /etc/tbot, the tbot-*.service units and the tbotctl alias."
    echo "Recorded presses stay in $new/sessions (they are the same files). --rollback is impossible afterwards."
    read -r -p "Type DELETE to go on: " answer
    [[ $answer == DELETE ]] || { echo "nothing deleted"; exit 1; }
    for u in "${units[@]}"; do sudo rm -f "/etc/systemd/system/tbot-$u.service"; done
    sudo systemctl daemon-reload
    sudo rm -f /usr/local/bin/tbotctl
    sudo rm -rf /etc/tbot /run/tbot "$HOME/tbot-venv" "$HOME/TBOT"
    sudo rm -f "$state"
    sync
    echo "TBOT install removed. Side copies made by test sessions (~/TBOT-ae and the like) were left alone."
    ;;
*) sed -n '2,13p' "$0"; exit 2 ;;
esac
