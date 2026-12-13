# mageguild-linux (AUR package)

Arch Linux packaging for **Mage Guild 2.0.3** (2011), a freeware fantasy roguelike by Nahjor of
Lukos Software, together with its level editor.

Install it from the AUR with `paru -S mageguild-linux` (or `yay -S mageguild-linux`), then start the
game with `mageguild` and the editor with `mageguild-editor`.

This repository holds only the build recipe. The game is downloaded at build time from the
Wayback Machine's copy of the original release, since the Lukos Software site is gone.

## How it runs

Mage Guild is a .NET program, so it runs on Linux under Mono without being rewritten. Two things are
adjusted, and the game's own code is otherwise untouched:

- **Start-up crash:** the game's drawing library, `Phasma.dll`, draws into 16-bit off-screen images,
  which Mono's graphics library cannot draw onto ("Not enough memory to complete operation").
  The build switches those three images to 32-bit colour.
- **Writable files:** the game keeps its saves, options, scores, scenarios and mods in its own folder.
  The launcher gives each user `~/.local/share/mageguild`, which links to the installed game and holds
  everything you create.

Courier New, the game's font, is replaced by Liberation Mono, which has the same character widths.
