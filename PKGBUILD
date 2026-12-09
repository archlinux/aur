# Maintainer: n0yd <deehark87 at gmail dot com>
pkgname=gt-mod-manager-bin
pkgver=1.1.0
pkgrel=1
pkgdesc='Desktop mod manager for GT3 Revisited and GT4 Revisited, packaged from the official Linux AppImage'
arch=('x86_64')
url='https://github.com/sxdot/GT-Mod-Manager'
license=('LGPL-3.0-or-later')
depends=('bash' 'glibc' 'gcc-libs' 'zlib' 'fontconfig' 'freetype2' 'libglvnd' 'libx11' 'libxcb' 'libxkbcommon'
         'wayland' 'hicolor-icon-theme' 'harfbuzz' 'libice' 'libsm')
makedepends=('squashfs-tools')
optdepends=('gt3-revisited-bin: play the mods installed for Gran Turismo 3 Revisited'
            'gt4-revisited-bin: play the mods installed for Gran Turismo 4 Revisited')
provides=("gt-mod-manager=$pkgver")
conflicts=('gt-mod-manager')
options=('!strip' '!debug')

_appimage="GTModManager-$pkgver.AppImage"
source=("$_appimage::$url/releases/download/v$pkgver/GTModManager-$pkgver-linux-$CARCH.AppImage"
        "LICENSE-$pkgver::https://raw.githubusercontent.com/sxdot/GT-Mod-Manager/v$pkgver/LICENSE"
        "COPYING-$pkgver::https://raw.githubusercontent.com/sxdot/GT-Mod-Manager/v$pkgver/COPYING")
noextract=("$_appimage")
sha256sums=('050f5504ad9e13b3c9ab2abefcf3c78be067c4917ee61f11aa3f9711972a8236'
            '996af0513df21f7496288951c41428a03c174e9e4a9d63665c57d670f845ccb1'
            'fb981668c18a279e285fc4d83fba1e836cc84dd4daa73c9697d3cfd2d8aca6e0')

# The AppImage's own files (the app, its installer and car converter helpers, and the Qt runtime) are installed as
# they are, so the app starts without FUSE or an AppImage launcher.
prepare() {
  cd "$srcdir"
  chmod +x "$_appimage"
  local offset
  offset=$(APPIMAGELAUNCHER_DISABLE=1 "./$_appimage" --appimage-offset) || return 1
  if [[ ! $offset =~ ^[1-9][0-9]*$ ]]; then
    printf 'Could not locate the SquashFS payload in %s\n' "$_appimage" >&2
    return 1
  fi
  rm -rf squashfs-root
  unsquashfs -processors 4 -no-progress -offset "$offset" "$_appimage"
}

package() {
  cd "$srcdir"
  install -d "$pkgdir/opt"
  cp -a --no-preserve=ownership squashfs-root "$pkgdir/opt/gt-mod-manager"
  chmod -R u+rwX,go+rX,go-w "$pkgdir/opt/gt-mod-manager"

  install -d "$pkgdir/usr/bin"
  cat > "$pkgdir/usr/bin/gtmodmanager" <<'LAUNCHER'
#!/bin/sh
exec /opt/gt-mod-manager/AppRun "$@"
LAUNCHER
  chmod 755 "$pkgdir/usr/bin/gtmodmanager"

  install -Dm644 squashfs-root/usr/share/applications/gtmodmanager.desktop \
    "$pkgdir/usr/share/applications/gtmodmanager.desktop"
  install -Dm644 squashfs-root/usr/share/icons/hicolor/128x128/apps/gtmodmanager.png \
    "$pkgdir/usr/share/icons/hicolor/128x128/apps/gtmodmanager.png"
  install -Dm644 "LICENSE-$pkgver" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 "COPYING-$pkgver" "$pkgdir/usr/share/licenses/$pkgname/COPYING"
}
