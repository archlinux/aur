# tggw-linux (AUR package)

Arch Linux packaging for **The Ground Gives Way** 2.6, a freeware coffeebreak roguelike, run under Wine.

## Credits

- **The Ground Gives Way** is made by **BtS**, 2014–2022. News, downloads, FAQ and the manual are at
  [www.thegroundgivesway.com](https://www.thegroundgivesway.com/). Bug reports about the game itself go
  to the author (see the game's `readme.txt`), not to this package.
- [Pilcrow182's TGGW launcher](https://github.com/Pilcrow182/tggw_launcher) was the earlier way to play
  it on Linux: an AppImage with its own copy of Wine. This package uses the system's Wine instead.
- The game runs on [Wine](https://www.winehq.org/).

This package contains no part of the game. It downloads the official release from the game's own site
and checks it against a known checksum.

## Install

```sh
paru -S tggw-linux
```

Then start **The Ground Gives Way** from the applications menu, or run `tggw`.

## How it runs

The game is a 32-bit Windows console program. The `tggw` launcher:

- opens it in Wine's own console window (`wineconsole`). Run directly in a Linux terminal, its curses
  library crashes, because it needs a real Windows console;
- gives each user a folder, `~/.local/share/tggw/game`, whose files link to the installed game. The game
  saves (`slot0`, `slot1`, ...) and keeps its settings (`TGGW.ini`) next to its program, so they end up
  there;
- uses its own Wine prefix, `~/.local/share/tggw/wine`, and leaves `~/.wine` alone. The first start
  takes a little longer while Wine sets it up.

The game's `readme.txt` and `reference.html` are installed in `/usr/share/doc/tggw-linux/`.
