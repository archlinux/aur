# qt6-topqml

AUR package for [topqml](https://github.com/alexindigo/topqml) — Qt6/QML
module: system monitoring collectors (btop-derived) with QML bindings.

## Contents

- `PKGBUILD` — Arch Linux package build script.
- `.SRCINFO` — AUR package metadata (auto-generated from PKGBUILD).

## Dependencies

- **Runtime**: glibc, libgcc, libstdc++, qt6-base and qt6-declarative (Qt 6.9 or newer)
- **Build**: cmake

## Building

```
makepkg -si
```

## Maintenance

### Update .SRCINFO after PKGBUILD changes

A pre-commit hook is provided (`pre-commit.sh`) that regenerates
`.SRCINFO` and runs `namcap PKGBUILD` in rootless Podman whenever `PKGBUILD` is staged.

On a fresh clone, install it:

```
cp pre-commit.sh .git/hooks/pre-commit
```

### Bump pkgrel

Bump `pkgrel` in PKGBUILD when the PKGBUILD itself changes (but
upstream hasn't released a new version). Re-run `.SRCINFO` generation
after.

### Push to AUR

```
git add -A && git commit -m "description of changes"
git push
```
