# mageguild-linux (AUR package)

Arch Linux packaging for **Mage Guild 2.0.3** (2011), a freeware fantasy roguelike by Nahjor of
Lukos Software, together with its level editor.

Install it from the AUR with `paru -S mageguild-linux` (or `yay -S mageguild-linux`), then start the
game with `mageguild` and the editor with `mageguild-editor`.

This repository holds only the build recipe. The game is downloaded at build time from the
Wayback Machine's copy of the original release, since the Lukos Software site is gone.

## How it runs

Mage Guild is a .NET program, so it runs on Linux under Mono without being rewritten. The game's own
code is untouched; its drawing library, `Phasma.dll`, gets a few small fixes at build time
(see `patch-phasma.py` and `glyph-cache.cs`):

- **Start-up crash:** it draws into 16-bit off-screen images, which Mono's graphics library cannot draw
  onto ("Not enough memory to complete operation"). They become 32-bit.
- **Parts of the window not updating:** it keeps the window's drawing surface from start-up, which
  under Mono stays the size the window was then. After the window grows, the area past the old edge was
  never redrawn (for example, the main menu's right-hand arrow stayed behind). A new surface is now made
  whenever the window's size changes.
- **Leftover marks:** it shifts each character left to cancel the padding Windows puts before text.
  Mono puts none, so characters spilled into the cell to their left and left marks behind. They are now
  drawn where Windows draws them.
- **Slow main menu:** the animated fire behind the menu redraws about 900 characters ten times a second.
  Drawing text is slow under Mono, and the library also made new drawing objects for every character
  without freeing them, so the menu alone kept most of a CPU core busy and memory kept growing. Each
  character is now drawn once and then copied, drawing objects are reused, and cells that would come out
  the same are not redrawn. The menu now uses about a fifth of a core, and memory stays flat.

The launcher also handles one more thing:

- **Writable files:** the game keeps its saves, options, scores, scenarios and mods in its own folder.
  The launcher gives each user `~/.local/share/mageguild`, which links to the installed game and holds
  everything you create.

Courier New, the game's font, is replaced by Liberation Mono, which has the same character widths.
