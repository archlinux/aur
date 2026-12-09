# Maintainer: Paco Navarrete <paco.j.navarrete@gmail.com>

pkgname=kagan-bin
pkgver=0.21.0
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
sha256sums_x86_64=('9a1ec22dfa1b8870a4ad00828d6d5e030fb3d47c4983e9a5bb0f27abb55704f9')
sha256sums_aarch64=('779748b9defd7cde95dc1d65df2936f85d57986a423437658876575b1536e63e')

package() {
  case "$CARCH" in
    x86_64) local debarch=amd64 ;;
    aarch64) local debarch=arm64 ;;
  esac
  bsdtar -xOf "$srcdir/kagan-${pkgver}-${debarch}.deb" data.tar.gz \
    | bsdtar -xf - -C "$pkgdir"
}
