# TrueShot Pi access

Credentials for the gun's Pi 3B. Kept in the repo on purpose: the Pi is a bench device that is almost never on a network.

| | |
|---|---|
| Hostname | `trueshot` (`trueshot.local` over mDNS; on the home LAN it was 192.168.0.168) |
| User | `pi` |
| Password | `dTXXu2mkqZMi` (console and SSH; sudo needs no password) |
| SSH key | `trueshot_pi_ed25519` in this folder |

```bash
ssh -i software/pi/trueshot_pi_ed25519 pi@trueshot.local
```

The laptop's `~/.ssh/id_ed25519` and hunter-pc's key are also authorized, so plain `ssh pi@trueshot.local` works from those.
On Windows, OpenSSH rejects a private key other users can read; if it complains, copy the key to `~/.ssh/` first.

## A gun set up before the rename (TBOT)

The project was called TBOT until 2026-11-28. A Pi installed then has `~/TBOT/software`, `~/tbot-venv`,
`tbot-*.service`, `/etc/tbot/boot-mode` and the hostname `tbot`. Copy the new tree to `~/TrueShot/software`, then
`~/TrueShot/software/scripts/migrate_from_tbot.sh --hostname` moves the services, the power-up mode, calibration and
recorded presses over (`--rollback` undoes it, `--cleanup` deletes the old install later). Reboot afterwards.

## Reflashing the SD card

1. Download the Raspberry Pi OS Lite arm64 image (2026-10-06 trixie was used) and decompress the `.img.xz`.
2. `git archive --prefix=software/ -o trueshot-software.tar.gz HEAD:software` (unpacked into `~/TrueShot` on first boot).
3. From an elevated PowerShell, after checking the card's disk number with `Get-Disk`:
   `powershell -ExecutionPolicy Bypass -File software\pi\flash.ps1 -DiskNumber <n> -Image <img> -Tarball trueshot-software.tar.gz`
4. `boot/user-data` and `boot/network-config` are the cloud-init files it copies onto the boot partition.
5. First boot takes a few minutes (cloud-init, then a reboot). Then run `sudo ./scripts/pi_setup.sh` (docs/PROTOTYPING.md).

## Direct ethernet to the laptop (no router)

With nothing handing out DHCP, NetworkManager used to give up after 45 s, mark the wired connection failed and
bounce eth0 (the link LEDs blink, SSH drops; it looks like the Pi resetting but it is not). Fixed on the SD card
2026-11-16 (not in `boot/network-config`, so redo it after a reflash):

```bash
sudo nmcli con mod "Wired connection 1" ipv4.method auto ipv4.addresses 169.254.20.20/16 \
    ipv4.dhcp-timeout infinity ipv4.may-fail yes
sudo nmcli con up "Wired connection 1"
```

DHCP still works on a LAN; on a direct cable the Pi is always `169.254.20.20` (`ssh pi@169.254.20.20`, stream at
`http://169.254.20.20:8080/`). The laptop gets a 169.254.x.x address on its own.
