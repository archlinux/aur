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

- runs it full screen in xterm. Wine passes the game's output straight to the terminal, so a move shows
  up in about 45 ms, roughly twice as fast as in Wine's own console window, which waits 50 ms before
  drawing anything new;
- picks the largest font that fits the game's 92×38 characters on your screen, and starts the game only
  once the terminal really has that size (the game crashes in anything smaller than about 91×37). The
  size it finds is remembered for next time;
- has xterm send the game's vi keys (`k` `j` `h` `l`) for the arrow keys. Wine passes terminal arrow
  keys on in a form the game's curses library mistakes for number pad keys, which it ignores;
- names the console before starting the game. Without a title, the game fills it with leftover memory,
  which shows up as a row of junk on the screen;
- gives each user a folder, `~/.local/share/tggw/game`, whose files link to the installed game. The game
  saves (`slot0`, `slot1`, ...) and keeps its settings (`TGGW.ini`) next to its program, so they end up
  there;
- uses its own Wine prefix, `~/.local/share/tggw/wine`, and leaves `~/.wine` alone. The first start
  takes a little longer while Wine sets it up.

xterm runs on any X11 desktop and on Wayland desktops through XWayland, like Wine itself.

### Settings

Set these when starting the game, for example `TGGW_WINDOWED=1 tggw`:

- `TGGW_FONT_SIZE=N`: font size in pixels, instead of the largest that fits.
- `TGGW_WINDOWED=1`: a 92×38 window instead of full screen.
- `TGGW_WINECONSOLE=1`: use Wine's console window instead of xterm (slower, but doesn't need the
  arrow-key workaround).

### Known limits

- **The game doesn't stretch.** It always draws 92×38 characters, so on wide screens there is empty
  space to its right.
- **Quit with Save & quit.** If the window is closed or the game is killed mid-run, the game marks that
  save `<invalid>` (its own rule against save-scumming) and offers to recover it next time.

The game's `readme.txt` and `reference.html` are installed in `/usr/share/doc/tggw-linux/`.
