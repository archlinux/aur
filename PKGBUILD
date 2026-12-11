# Maintainer: Rodney Osodo <socials@rodneyosodo.com>

# Installs the official AppImage unchanged. CI updates pkgver and the checksums when upstream releases
# (see .github/workflows/release-packages.yml).

pkgname=guitarist-tools-appimage
_pkgname=guitarist-tools
pkgver=2.18.0
pkgrel=1
pkgdesc='Local-first guitar practice studio and Neural Amp Modeler rig (AppImage)'
arch=(x86_64)
url='https://guitarist.tools'
license=(MIT)
depends=(
  alsa-lib
  fontconfig
  freetype2
  fuse2
  gcc-libs
  glibc
  harfbuzz
  hicolor-icon-theme
  libdrm
  libgpg-error
  libx11
  mesa
  wayland
)
makedepends=(binutils squashfs-tools)
provides=("$_pkgname")
conflicts=("$_pkgname" "$_pkgname-bin" "$_pkgname-git")
options=(!strip !debug)
_appimage="Guitarist.Tools_${pkgver}_amd64.AppImage"
source=(
  "$_appimage::https://github.com/Guitarist-Tools/guitarist.tools/releases/download/v$pkgver/$_appimage"
  "LICENSE-$pkgver::https://raw.githubusercontent.com/Guitarist-Tools/guitarist.tools/v$pkgver/LICENSE"
)
noextract=("$_appimage")
sha256sums=('8f5559fa48e51cb442e16a2f7f5b9550762b1454f425b6872f54fe6888dc01fa'
            '2130d8694c3b35ac340097c9ba4019a4fb0ef1d3b353b4308b5a6a2436eea200')

prepare() {
  # Take the desktop entry and icons out of the AppImage's squashfs without running it. The squashfs starts where the
  # ELF runtime ends, after its section headers.
  local offset
  offset=$(readelf -h "$_appimage" | awk -F: '
    /Start of section headers/ { start = $2 + 0 }
    /Size of section headers/ { size = $2 + 0 }
    /Number of section headers/ { count = $2 + 0 }
    END { print start + size * count }')
  rm -rf squashfs-root
  unsquashfs -q -n -o "$offset" -d squashfs-root "$_appimage" \
    '*.desktop' usr/share/applications usr/share/icons
}

package() {
  install -Dm755 "$_appimage" "$pkgdir/opt/$pkgname/Guitarist.Tools.AppImage"

  install -dm755 "$pkgdir/usr/bin"
  printf '#!/bin/sh\nexec /opt/%s/Guitarist.Tools.AppImage "$@"\n' "$pkgname" >"$pkgdir/usr/bin/$_pkgname"
  chmod 755 "$pkgdir/usr/bin/$_pkgname"

  sed -e "s|^Exec=.*|Exec=$_pkgname %U|" \
    -e 's|^Categories=.*|Categories=AudioVideo;Audio;|' \
    "squashfs-root/usr/share/applications/Guitarist Tools.desktop" |
    install -Dm644 /dev/stdin "$pkgdir/usr/share/applications/$_pkgname.desktop"
  cp -r --no-preserve=mode squashfs-root/usr/share/icons "$pkgdir/usr/share/"
  find "$pkgdir/usr/share/icons" -type d -empty -delete

  install -Dm644 "LICENSE-$pkgver" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
