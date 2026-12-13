# mission-thunderbolt-linux (AUR package)

Arch Linux packaging for **Mission: THUNDERBOLT** (1992–1996), the classic Mac OS sci-fi roguelike by
Dave Scheifler, published by Casady & Greene.

Install it from the AUR with `paru -S mission-thunderbolt-linux` (or `yay -S mission-thunderbolt-linux`);
the game is started with `mission-thunderbolt` or from the app menu.

This repository holds only the build recipe and a launcher. **The game is not included**: its license
forbids redistribution, so you need your own copy of the Mac version (2.0).

## How it works

The game is a 68k Macintosh application. It runs under [Executor 2000](https://github.com/autc04/executor),
an open-source re-implementation of the classic Mac OS Toolbox, so no Apple ROM or Mac system software
is needed. The package builds Executor's SDL2 front end with a patch
(`executor-sdl2-sound-scaling.patch`) that adds:

- real sound output (the SDL2 front end only had a silent stub), with a fix for noise caused by
  uninitialised audio buffers, and a volume setting;
- a fix for Executor's inverted `--nosound` switch, which kept sound disabled;
- a resizable window with sharp scaling of the 640×480 Mac screen, opening maximized; F11 or Alt+Enter
  toggles fullscreen;
- a proper window title and Wayland app id, so the desktop shows the game's name and icon;
- clean shutdown, and a forced quit on a second window close (the game ignores ⌘Q on some screens).

## First run

On first start the launcher asks for your game folder (the one containing `Mission THUNDERBOLT`).
It accepts the Mac files with their resource forks saved as `Name.rsrc` AppleDouble files, converts them
into the layout Executor reads, and extracts the game's own icon for the app menu.

To import again later: `mission-thunderbolt --setup [folder]`, or use "Re-import Game Folder…" in the
menu entry's right-click menu.

Saved characters, preferences, the scoreboard and Executor's settings live in
`~/.local/share/mission-thunderbolt`.

## Options

```
mission-thunderbolt [--fullscreen | --window] [--nosound] [--overview]
```

- The map starts in the game's Close-up View; `--overview` starts it zoomed out.
- `MT_VOLUME=0..100` sets the sound volume (default 35; the original 8-bit sounds are very loud).
- Start a new game with **File → New**. The game occasionally asks a copy-protection question that is
  answered from the printed chart that came with the original box.

## Credits

Mission: THUNDERBOLT © Dave Scheifler / Casady & Greene. Executor © ARDI, C. W. Betts and Wolfgang Thaller
(MIT; the bundled cxmon debugger is GPL-2.0-or-later). Launcher and packaging: BurekOne (MIT).
