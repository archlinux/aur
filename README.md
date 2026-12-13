# dungeonfray-linux (AUR package)

Arch Linux packaging for **Dungeon Fray 0.8** (2013), a roguelike/puzzle game by Nitesh Gupta.

Install it from the AUR with `paru -S dungeonfray-linux` (or `yay -S dungeonfray-linux`); the game itself is still started with `dungeonfray`.

This repository holds only the build recipe. The game is not redistributed here (its license forbids that).

## Install

ModDB blocks automated downloads and the game's license doesn't allow hosting a copy anywhere else,
so the game itself has to be downloaded in a browser:

1. Open <https://www.moddb.com/downloads/start/111916> in your browser: the download of
   `dungeonfray0.8full-linux-only.tar.gz` starts by itself (ModDB's
   [page for it](https://www.moddb.com/games/dungeon-fray/downloads/dungeon-fray-08-full-version-for-linux)).
   Save it to your Downloads folder.
2. Install the package:

   ```bash
   paru -S dungeonfray-linux
   ```

   The build picks the archive up from your Downloads folder (or from next to the `PKGBUILD`) and checks
   its checksum. If you run the install before downloading, it stops and tells you what to do.

The `[multilib]` repository must be enabled, because the game is a 32-bit build.

## Compatibility fixes

The game binary is untouched. The `dungeonfray` launcher only adjusts the environment it runs in:

- **Sound / start-up crash:** the bundled 2013 ALSA library cannot load modern PipeWire or PulseAudio
  plugins, so the game crashes right after start. The launcher loads the system's `lib32-alsa-lib` instead.
- **Fullscreen:** with `lib32-sdl12-compat` (AUR) installed, the game runs on modern SDL and F11 fullscreen
  is scaled to your desktop instead of switching the monitor's resolution.
  Set `DUNGEONFRAY_BUNDLED_SDL=1` to use the game's own SDL instead.

Saves and settings are kept in `~/.dungeonfray`.
