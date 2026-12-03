# camilladsp-bin (Arch packaging notes)

Prebuilt upstream CamillaDSP, run as a **systemd user service**.

## Layout

| What | Where |
|---|---|
| binary | `/usr/bin/camilladsp` |
| user unit | `/usr/lib/systemd/user/camilladsp.service` |
| configs | `~/.config/camilladsp/configs/` |
| filter coefficients | `~/.config/camilladsp/coeffs/` |
| state file (active config, volume, mute) | `~/.local/state/camilladsp/statefile.yml` |
| log (rotated, 10 MiB x 3) | `~/.local/state/camilladsp/camilladsp.log` |
| examples | `/usr/share/doc/camilladsp-bin/examples/` |

Paths follow `$XDG_CONFIG_HOME` / `$XDG_STATE_HOME`. The unit creates the
directories on start.

## Quick start

    systemctl --user enable --now camilladsp.service

The unit starts with `--wait`: it idles until a config is loaded through the
websocket API (`camillagui-bin` does this) or listed in the state file.
To start from a config directly:

    camilladsp ~/.config/camilladsp/configs/myconfig.yml

## Migrating from an older layout

Configs can contain **absolute** coefficient paths (for example
`filename: /home/joshua/camilladsp/configs/../coeffs/foo.wav`, as written by
the GUI). If you move your files, those paths go stale and camilladsp exits at
startup with `Invalid filter '...'. Reason: No such file or directory`.
Find and fix them:

    grep -rn 'filename:' ~/.config/camilladsp/configs

Relative paths such as `../coeffs/foo.wav` survive moves: upstream resolves
them against the config file's directory first, then the working directory.
The state file also stores an absolute `config_path`; update it too.

## Security: websocket binds to localhost

CamillaDSP's websocket control port (1234) is reachable only from 127.0.0.1.
The websocket has no authentication. To expose it anyway, add a drop-in that
passes `-a ADDRESS`.

## Realtime scheduling (optional, recommended for low latency)

A user service cannot raise its own priority without an rlimit. Install
`realtime-privileges`, add yourself to the `realtime` group, log in again,
then copy `examples/realtime.conf` to
`~/.config/systemd/user/camilladsp.service.d/realtime.conf` and restart.
Verify with `chrt -p $(pidof camilladsp)` (expect SCHED_FIFO, priority 10).

## USB interface not ready at boot

USB audio can appear a few seconds after the user manager starts, especially
with lingering. camilladsp does not retry when its playback device is missing:
the service shows *active* but is silent. If that happens after a reboot, use
`examples/wait-for-card.conf` (set your card name; see the file) as a drop-in
at `~/.config/systemd/user/camilladsp.service.d/wait-for-card.conf`.
It waits for the card *and* for udev to settle: the card is listed before its
`/dev/snd` nodes have usable permissions.

## Starting at boot

User services start at login. For headless/boot start:
`loginctl enable-linger $USER`.

## Start volume

The state file's volume applies immediately at startup. For a safe level,
add `-g -40` (or similar) to `ExecStart` in a drop-in.

## ALSA loopback + PipeWire

To play desktop audio through CamillaDSP, create a PipeWire sink that writes
into an ALSA loopback device and have CamillaDSP capture from the other end of
it (`device: hw:Loopback,1`).

1. Load the module: copy `examples/snd-aloop.conf` to `/etc/modules-load.d/`
   (or `sudo modprobe snd-aloop` for now).
2. Copy `examples/pipewire-sink.conf` to
   `~/.config/pipewire/pipewire.conf.d/camilladsp.conf`, adjust rate and
   channels to match your CamillaDSP config, and restart PipeWire.
3. Choose the "CamillaDSP" sink in your sound settings.
