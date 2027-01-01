# linux-cachy_os-surface-pro-8
Setup Guide and individual Tweaks for Linux CachyOS with Gnome on the Surface 8 Pro



## Installation
1. Installed Cachy OS with the official Installer
2. Added the linux-surface Kernel (see: https://github.com/linux-surface/linux-surface)
3. Added internal Camera Support (see: https://github.com/florian203/ov5693-surface-camera-setup)


## Tweaks (add-ons, fixed some bugs)

### Installed Extensions:
- `lock-guard@fthx`
- `dash-to-dock@micxgx.gmail.com`
- `extension-list@tu.berry`
- `tiling-assistant@leleat-on-github`
- `AlphabeticalAppGrid@stuarthayhurst`
- `logomenu@aryan_k`
- `monitor@astraext.github.io`
- `places-menu@gnome-shell-extensions.gcampax.github.com`
- `tailscale-gnome-qs@tailscale-qs.github.io`
- `wiggly@mojarch`
- `wol@mnorlin.se`
- `todoWidget@Hamza-Djellal.github.com`
- `custom-command-toggle@storageb.github.com`
- `gsconnect@andyholmes.github.io`
- `PrivacyMenu@stuarthayhurst`
- `top-bar-organizer-plus@shibasishpaul.github.com`
- `copyous@boerdereinar.dev` -> custom shortcut super + v (changed super + m to message overview)
- `nosleep@ilyasturki.com`
- `app-hider@lynith.dev`
- `screen-rotate@shyzus.github.io`
- `touchup@mityax`
- `in-picture@filiprund.cz`
- `shotzy@SamkitJain660.github.io`
- `hidetopbar@mathieu.bidon.ca`
- `gnome-screenshot-touch-pen-fix@florian203.github.com` → fixes Surface Slim Pen 2 issues while taking Screenshots
- `gnome-osk-on-tap@florian203.github.com` → fixes not working osk in wayland apps
- `codex-usage-indicator@stone.dev` (inactive)
- `claude-quota@andrearicchi.com` (inactive)

### Fixed Stylus bugs
- fixed Surface Slim Pen 2 screenshot issue:
  - made an extension that's active while the screenshot window is open and ignores short gaps between stylus touch on touch screen
  - https://github.com/florian203/gnome-screenshot-touch-pen-fix
- fixed Palm Rejection:
> ```console
> sudo mkdir -p /etc/iptsd.d
> printf '[Touchscreen]\nDisableOnStylus = true\nDisableOnPalm = true\n' | sudo tee /etc/iptsd.d/99-palm.conf
> sudo systemctl restart 'iptsd@'
> journalctl -b -u 'iptsd@' --no-pager | grep -i "loading config" | tail
> ```

### Fixed ~3s freeze after user login
TODO

## Installed custom Rnote with additional features: https://github.com/florian203-organisation/rnote_ai-generated_features

### Added remote Drives with auto mount at startup
LocalDisk of Windows
- with default disk application of gnome
- "nosuid,nodev,nofail,x-gvfs-name=Local%20Disk%20%28Windows%29,uid=1000,gid=1000,dmask=022,fmask=133"
- mount point: /mnt/localDisk

Google Drive
- with RClone
- after some days Google Login times out. Re-Login with gdrive-login.py
