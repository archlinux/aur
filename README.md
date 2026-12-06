# qt6-glassqml

Arch Linux package for [GlassQml](https://github.com/alexindigo/glassqml),
a Qt Quick module for frosted text, masks, and surfaces.

## Build and install

```sh
makepkg -si
```

The package installs the `GlassQml` import under `/usr/lib/qt6/qml`.
It depends on `qt6-base` and `qt6-declarative` and builds with CMake,
Ninja, and `qt6-shadertools`.

## Maintenance

On a fresh clone, install the pre-commit hook:

```sh
install -m 755 pre-commit.sh .git/hooks/pre-commit
```

When `PKGBUILD` is staged, the hook regenerates `.SRCINFO` and runs
`namcap` on the staged recipe inside rootless Podman. Build and test in
the package verification VM. Bump `pkgrel` for packaging-only changes;
reset it to `1` for a new upstream version.

The packaging files are [0BSD](LICENSE). The packaged library is
LGPL-3.0-or-later.
