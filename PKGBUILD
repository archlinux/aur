
# Maintainer: n3m351S <71968220+n3m351S@users.noreply.github.com>

pkgname=guitarist-tools-bin
pkgver=2.22.0
pkgrel=1
pkgdesc="Unofficial binary package of Guitarist Tools for Arch Linux"
arch=('x86_64')
url="https://github.com/Guitarist-Tools/guitarist.tools"
license=('MIT')

depends=(
  'webkit2gtk-4.1'
  'gtk3'
  'alsa-lib'
  'gstreamer'
  'gst-plugins-base-libs'
)

makedepends=('libarchive')

source=(
  "guitarist-tools-${pkgver}.deb::https://github.com/Guitarist-Tools/guitarist.tools/releases/download/v${pkgver}/Guitarist.Tools_${pkgver}_amd64.deb"
  "LICENSE-MIT::https://raw.githubusercontent.com/Guitarist-Tools/guitarist.tools/v${pkgver}/LICENSE"
)

sha256sums=('aa2bccbfc19713c9cfa36ceeebe7a49530a4d8870a552e711f40ae3ef60ea820'
            '2130d8694c3b35ac340097c9ba4019a4fb0ef1d3b353b4308b5a6a2436eea200')


prepare() {
  mkdir -p "$srcdir/deb" "$srcdir/pkgroot"

  bsdtar -xf "$srcdir/guitarist-tools-${pkgver}.deb" \
    -C "$srcdir/deb"

  local data_archive
  data_archive=$(find "$srcdir/deb" -maxdepth 1 -type f \
    -name 'data.tar.*' -print -quit)

  [[ -n "$data_archive" ]] || {
    error "Arquivo data.tar não encontrado no pacote Debian."
    return 1
  }

  bsdtar -xf "$data_archive" -C "$srcdir/pkgroot"
}

package() {
  local root="$srcdir/pkgroot"

  install -Dm755 \
    "$root/usr/bin/guitarist-tools-desktop" \
    "$pkgdir/usr/bin/guitarist-tools-desktop"

  install -d "$pkgdir/usr/lib"
  cp -a "$root/usr/lib/Guitarist Tools" "$pkgdir/usr/lib/"

  install -Dm644 \
    "$root/usr/share/applications/Guitarist Tools.desktop" \
    "$pkgdir/usr/share/applications/Guitarist Tools.desktop"

  cp -a "$root/usr/share/icons/hicolor" "$pkgdir/usr/share/icons/"

  install -Dm644 \
    "$root/usr/share/icons/hicolor/512x512/apps/guitarist-tools-desktop.png" \
    "$pkgdir/usr/share/pixmaps/guitarist-tools-arch.png"

  sed -i \
    "s|^Name=.*|Name=Guitarist Tools (Arch)|; s|^Icon=.*|Icon=/usr/share/pixmaps/guitarist-tools-arch.png|" \
    "$pkgdir/usr/share/applications/Guitarist Tools.desktop"

  install -Dm644 "$srcdir/LICENSE-MIT" \
    "$pkgdir/usr/share/licenses/$pkgname/LICENSE-MIT"
}
