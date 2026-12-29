#!/usr/bin/env python3
"""Reconnect Google Drive and verify the mount at /mnt/gdrive."""

import subprocess as sp
import sys

service = "rclone-gdrive.service"
mount_path = "/mnt/gdrive"

try:
    print("In your browser, approve access using the same Google account as before.", flush=True)
    sp.run(["rclone", "config", "reconnect", "gdrive:", "--auto-confirm"], check=True)
    sp.run(["rclone", "lsf", "gdrive:", "--max-depth", "1"],
           check=True, stdout=sp.DEVNULL, timeout=30)

    if sp.run(["systemctl", "--user", "is-failed", "--quiet", service]).returncode == 0:
        sp.run(["systemctl", "--user", "reset-failed", service], check=True)
    sp.run(["systemctl", "--user", "restart", service], check=True)
    sp.run(["mountpoint", "-q", mount_path], check=True)
    sp.run(["ls", "-A", mount_path], check=True, stdout=sp.DEVNULL, timeout=30)
except KeyboardInterrupt:
    sys.exit("\nCanceled.")
except (OSError, sp.SubprocessError) as error:
    sys.exit(f"Could not reconnect Google Drive. {error}")

print(f"Google Drive is ready at {mount_path}.")
