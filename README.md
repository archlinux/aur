# camillagui-bin (Arch packaging notes)

Prebuilt upstream CamillaDSP web GUI backend (PyInstaller bundle), run as a
**systemd user service** alongside `camilladsp-bin`.

## Layout

| What | Where |
|---|---|
| bundle | `/usr/lib/camillagui/` |
| launcher | `/usr/bin/camillagui-backend` |
| user unit | `/usr/lib/systemd/user/camillagui.service` |
| backend settings (backup file) | `/etc/camillagui/camillagui.yml` |
| GUI settings (backup file) | `/etc/camillagui/gui-config.yml` |

Configs, coefficients, state and log are shared with `camilladsp-bin`
(`~/.config/camilladsp/`, `~/.local/state/camilladsp/`).

## Quick start

    systemctl --user enable --now camillagui.service

Then open http://127.0.0.1:5005 (the unit also starts `camilladsp.service`).

## Starting at boot

User services start at login. To have the GUI (and camilladsp) start at boot,
without logging in: `loginctl enable-linger $USER`.

## Security: listens on localhost by default

The GUI has **no authentication** and can upload files and change the active
DSP config, so `bind_address` is `127.0.0.1`. To reach it from another host
(for example through a reverse proxy), edit `/etc/camillagui/camillagui.yml`:

    bind_address: "0.0.0.0"    # or a specific interface address

and `systemctl --user restart camillagui`. Add authentication (e.g. at the
proxy) and restrict access with a firewall. Edits survive upgrades
(`backup=`); pacman writes a `.pacnew` if upstream defaults change.

## Symlinked config directories

If `~/.config/camilladsp` (or its `configs`/`coeffs` subdirectories) is a
symlink, for example into a dotfiles repository, the GUI shows no active
config and the backend logs `The config file path '...' is not in the config
dir '...'`. The backend resolves symlinks on the config file's path but not on
`config_dir`, so the two never match. camilladsp itself is unaffected. Set
`config_dir` and `coeff_dir` in `/etc/camillagui/camillagui.yml` to the real
directories (`readlink -f ~/.config/camilladsp/configs`) and restart the GUI.

## Per-user settings

To use a private settings file instead of `/etc/camillagui/camillagui.yml`:

    systemctl --user edit camillagui.service

    [Service]
    ExecStart=
    ExecStart=/usr/bin/camillagui-backend --config %E/camillagui/camillagui.yml
