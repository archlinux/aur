# dungeonfray-linux (AUR package)

Arch Linux packaging for **Dungeon Fray 0.8** (2013), a roguelike/puzzle game by Nitesh Gupta.

Install it from the AUR with `paru -S dungeonfray-linux` (or `yay -S dungeonfray-linux`); the game itself is still started with `dungeonfray`.

This repository holds only the build recipe. The game is not redistributed here (its license forbids that).

## Install

1. Download `dungeonfray0.8full-linux-only.tar.gz` from
   [ModDB](https://www.moddb.com/games/dungeon-fray/downloads/dungeon-fray-08-full-version-for-linux).
   ModDB blocks automated downloads, so this step is manual.
2. Put it next to the `PKGBUILD` and run:

   ```bash
   makepkg -si
   ```

The `[multilib]` repository must be enabled, because the game is a 32-bit build.

## Compatibility fixes

The game binary is untouched. The `dungeonfray` launcher only adjusts the environment it runs in:

- **Sound / start-up crash:** the bundled 2013 ALSA library cannot load modern PipeWire or PulseAudio
  plugins, so the game crashes right after start. The launcher loads the system's `lib32-alsa-lib` instead.
- **Fullscreen:** with `lib32-sdl12-compat` (AUR) installed, the game runs on modern SDL and F11 fullscreen
  is scaled to your desktop instead of switching the monitor's resolution.
  Set `DUNGEONFRAY_BUNDLED_SDL=1` to use the game's own SDL instead.

Saves and settings are kept in `~/.dungeonfray`.
