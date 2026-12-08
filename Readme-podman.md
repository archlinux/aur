# Podman setup

These instructions use rootless Podman and a systemd user session on Arch Linux.
Run the commands as the user who owns the application data.

## Upgrade from Compose

Before upgrading a Compose installation, stop its timer and services:

```bash
systemctl --user disable --now sabnzbd-podman-update.timer
systemctl --user stop sabnzbd-podman-update.service
systemctl --user disable --now sabnzbd-podman.service
```

Keep your existing `~/.podman-sabnzbd.env` and data directories.
Compare your settings with the new sample. Replace each `*_PATH_PREFIX` with explicit paths to the same directories.
Specify the existing ports and time zone. Start or enable each application you used in `COMPOSE_PROFILES`.

## Install and configure

Build and install the package from the repository directory:

```bash
makepkg -si
```

For a new installation, copy the sample:

```bash
cp -n /usr/share/sabnzbd-podman/podman-sabnzbd.env.example ~/.podman-sabnzbd.env
```

Review `TZ` and every setting for each application you want. Replace the example paths with persistent, absolute host paths.
You can leave unused applications' settings unchanged.
Systemd does not expand `~`, `$HOME`, or other variables inside this file.
Create the directories and give your user write access before starting the services.
Use the same downloads directory for SABnzbd and Sonarr if they share `/downloads`.

Systemd requires `~/.podman-sabnzbd.env` to start the services. It does not read the packaged sample.
If a selected application lacks a required setting, its journal identifies the setting.

## Activate the applications

The package installs the rootless Quadlets in `/usr/share/containers/systemd/users/`.
Every user can start the services. Installation alone does not start them.
If you used version `0.6-1`, remove any personal Quadlet links pointing to `/usr/share/sabnzbd-podman/quadlet/`.

For example, to start only SABnzbd now:

```bash
systemctl --user daemon-reload
systemctl --user start sabnzbd.service
systemctl --user status sabnzbd.service
```

For automatic startup, enable the target for each selected application. For example, to run SABnzbd and NZBHydra2:

```bash
systemctl --user enable --now sabnzbd-podman@sabnzbd.target sabnzbd-podman@nzbhydra2.target
```

Use `sabnzbd-podman@sonarr.target` for Sonarr. To start enabled applications without logging in, run `loginctl enable-linger "$USER"`.

After editing the environment file, restart the affected services:

```bash
systemctl --user restart sabnzbd.service
journalctl --user -u sabnzbd.service -n 50
```

The services use `keep-id` and pass your user and group IDs to the LinuxServer.io images.
Container initialization runs as container root. Check the application process with `podman top sabnzbd user huser args`.

## Image updates

Enable Podman's scheduled updates for this user, or run an update now:

```bash
systemctl --user enable --now podman-auto-update.timer
systemctl --user start podman-auto-update.service
```

This timer also updates other eligible containers owned by your user.

## Deactivate an application

To stop an application and turn off its automatic startup:

```bash
systemctl --user disable --now sabnzbd-podman@sabnzbd.target
```

If you only started the service manually, run `systemctl --user stop sabnzbd.service`.
