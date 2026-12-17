# Maintainer: Paco Navarrete <paco.j.navarrete@gmail.com>

pkgname=kagan-bin
pkgver=0.26.2
pkgrel=1
pkgdesc='Desktop app for coding with agents'
arch=('x86_64' 'aarch64')
url='https://kagan.sh/'
license=('Apache-2.0')
depends=('webkit2gtk-4.1' 'libxkbcommon-x11' 'hicolor-icon-theme')
provides=('kagan')
conflicts=('kagan' 'kagan-appimage')
options=('!strip' '!debug')
source_x86_64=("kagan-$pkgver-amd64.deb::https://github.com/kagan-sh/kagan/releases/download/v$pkgver/kagan_${pkgver}_amd64.deb")
source_aarch64=("kagan-$pkgver-arm64.deb::https://github.com/kagan-sh/kagan/releases/download/v$pkgver/kagan_${pkgver}_arm64.deb")
sha256sums_x86_64=('26b772fa0b7756423f5e10b370fb38317007e1fda8f96a7b201e860a4bdd5fb7')
sha256sums_aarch64=('5fdbb1c991f3de7e8bdcc99072f410e13c5391444959665d97db9735ede653b4')

package() {
  case "$CARCH" in
    x86_64) local debarch=amd64 ;;
    aarch64) local debarch=arm64 ;;
  esac
  bsdtar -xOf "$srcdir/kagan-${pkgver}-${debarch}.deb" data.tar.gz \
    | bsdtar -xf - -C "$pkgdir"
}
