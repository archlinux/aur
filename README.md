# UkraineAlarm for Arch Linux and Manjaro

[Українська версія](README.uk.md)

## First launch

A fresh installation starts with **Тестовий регіон** (Test region, ID `0`). The status shown in this mode applies only to the test region. Choose your own area to receive local alerts. Package upgrades keep your selection.

Open **Ukrainealarm client** from the application menu, or run `ukrainealarm-client-gui` as your desktop user. The GUI starts the background client for your session when needed. On first launch it asks whether to open the GUI automatically at login. To see the main window, open the tray icon’s menu and choose **Відкрити**. The first connection may take a few seconds.

## Choose your area

Run the region selector and follow the prompts for your oblast, district and community.

```sh
sudo ukrainealarm-client reconfigure
```

The test region has no districts. The selector in client 0.2.2 can exit with `No results` if you select it manually. A fresh installation already has the test region configured.

Restart the desktop service to apply your selection.

```sh
systemctl --user restart ukrainealarm-client.service
```

## Background service

Enable the user service to receive alerts on every login, even before you open the GUI.

```sh
systemctl --user enable --now ukrainealarm-client.service
```

On a headless machine, use the system service. Run one instance at a time. If switching from the user service, stop and disable it first with `systemctl --user disable --now ukrainealarm-client.service`.

```sh
sudo systemctl enable --now ukrainealarm-client.service
```

After changing the region for the system service, run `sudo systemctl restart ukrainealarm-client.service`.

## Desktop and sound

The GUI uses X11. Wayland sessions need `xorg-xwayland`. The tray uses StatusNotifierItem. KDE Plasma supports it, and GNOME Shell users can install and enable `gnome-shell-extension-appindicator` to access the tray menu.

For desktop audio, use the user service and the ALSA integration for your sound server. Install `pipewire-alsa` for PipeWire or `pulseaudio-alsa` for PulseAudio. Set `play_sounds` in `/etc/ukrainealarm-client/config.ini` to enable or disable sound, then restart the active service.

If **Немає даних** (“No data”) persists, check the desktop service and its recent log.

```sh
systemctl --user status ukrainealarm-client.service
journalctl --user -u ukrainealarm-client.service -b -n 30
```
