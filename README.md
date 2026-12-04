# digger-git — AUR package

AUR packaging for [Digger Reloaded](https://github.com/directrix1/digger),
the maintained fork of sobomax/digger (itself the actively developed fork of
Andrew Jenner's Digger Remastered). Live-git build following the AUR VCS
package guidelines. Builds from the maintained fork at
`directrix1/digger`, which carries local improvements (e.g. resizable and
maximizable window with aspect ratio preserved, Alt-F11 to maximize, `/W`
startup flag) on top of sobomax/digger; switch the two URLs in the PKGBUILD
back to `sobomax/digger` if those ever get merged upstream.

## Why this package exists

The old AUR `digger` package builds an abandoned 2002 source snapshot from
digger.org and fails outright on modern toolchains: C23 made `bool` a
keyword (its `typedef int bool` is now a hard error), implicit function
declarations are errors since GCC 14, and its SDL 1.2 dependency is gone
from the repos. This package builds the maintained successor instead.

`provides`/`conflicts=('digger')` keep it mutually exclusive with the old
package, which installs the same `/usr/bin/digger`.

## Contents

- `PKGBUILD` — live git checkout, `pkgver()` in `r<commits>.<hash>` form
  (upstream has no tags), CMake build, `cmake --install`. The static
  `pkgver=` line is the baseline from the last verified build, following
  what mainstream `-git` packages do (paru-git, hyprland-git); refresh it
  when you push.
- `.SRCINFO` — regenerate with `makepkg --printsrcinfo` and always commit it.
- `LICENSE` — 0BSD for the packaging sources themselves.
- `LICENSE.Beerware` — beer-ware clause text installed into
  `/usr/share/licenses/digger-git/` next to upstream's GPL-2 and BSD-2
  texts, as namcap requires for non-common SPDX identifiers.
- `digger.desktop`, `digger.xpm` — menu entry and icon; upstream ships no
  standalone icon or desktop file.

## Maintenance

Per the VCS package guidelines, do **not** commit merely because upstream
gained commits; users get those automatically by rebuilding. Push only when
the packaging changes (dependencies, build flags, install paths). When you
do push, regenerate `.SRCINFO` first.

If upstream ever starts tagging releases, consider replacing this with a
versioned `digger` package (or adopting/displacing the legacy one).

## Notes

- `DIGGER_LTO=OFF` defers LTO policy to makepkg flags;
  `DIGGER_INSTRUMENTATION=OFF` is the production build;
  `DIGGER_WARNINGS_AS_ERRORS=OFF` insulates the package from warning churn
  on new toolchains.
- X11 is auto-detected by CMake (SDL window reparenting), so `libx11` is a
  runtime dep.
- namcap's `W` about the empty `usr/src/debug` dir in the auto `-debug`
  split is benign; its `E: Symlink ... non-existing` for `digger-debug`
  alone is a false positive that vanishes with the main package installed.
