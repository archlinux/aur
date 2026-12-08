# SABnzbd container services

Run SABnzbd, NZBHydra2, and Sonarr with rootless Podman and systemd user services on Arch Linux.

## Installation

Follow the [Podman setup guide](Readme-podman.md) to install `sabnzbd-podman` and configure `~/.podman-sabnzbd.env`.

## Manage services

After installing or updating the Quadlets, run `systemctl --user daemon-reload` as your regular user.
Quadlet generates the `.service` units. Use the packaged `.target` units to control startup at login.

| Action | SABnzbd command |
| --- | --- |
| Start now without changing login startup | `systemctl --user start sabnzbd.service` |
| Start now and at future logins | `systemctl --user enable --now sabnzbd-podman@sabnzbd.target` |
| Stop now and disable login startup | `systemctl --user disable --now sabnzbd-podman@sabnzbd.target` |
| Stop a manually started service | `systemctl --user stop sabnzbd.service` |

For NZBHydra2 or Sonarr, use `nzbhydra2` or `sonarr` before `.service` and after `@`.

## Applications

The Quadlet files use these LinuxServer.io images:

| Application | Image | Address with sample port |
| --- | --- | --- |
| SABnzbd | `lscr.io/linuxserver/sabnzbd:latest` | <http://localhost:8080> |
| NZBHydra2 | `lscr.io/linuxserver/nzbhydra2:latest` | <http://localhost:5076> |
| Sonarr | `lscr.io/linuxserver/sonarr:latest` | <http://localhost:8989> |

Published ports bind only to `127.0.0.1` on the host.

## Configuration rules

- Copy the sample to `~/.podman-sabnzbd.env`. Review `TZ` and the settings for your selected applications.
- Use persistent, absolute host paths. The services supply no default paths or ports.
- Create the host directories before starting containers.
- Configure application paths using container paths, such as `/downloads`, rather than host paths.
- Keep assignments in `NAME=value` form, without spaces around `=`.
- Put comments on separate lines. Systemd environment files do not support shell-style inline comments.
- Use literal absolute paths in user configuration files. Do not rely on `$HOME` or `~` expansion.

Run service-management commands on the host, not inside a restricted development sandbox.
