"""Test-suite isolation: never pick up a rig's config/local.toml (bench tools write it on the Pi)."""

import os

os.environ["TRUESHOT_LOCAL_CONFIG"] = ""
