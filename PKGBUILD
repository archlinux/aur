# Maintainer: Victor Benito Garcia Rocha <victorbenitogr@gmail.com>
pkgname=ganbaru-bin
pkgver=0.1.15
pkgrel=1
pkgdesc="Local, privacy-first productivity app for reducing procrastination and burnout"
arch=('x86_64')
url="https://github.com/opengrimoire/ganbaru"
license=('AGPL-3.0-only')
depends=(
  'alsa-lib'
  'gtk3'
  'hicolor-icon-theme'
  'libayatana-appindicator'
  'webkit2gtk-4.1'
)
makedepends=('libarchive')
provides=('ganbaru')
conflicts=('ganbaru')
options=('!strip' '!debug')
install=ganbaru-bin.install
source_x86_64=("ganbaru_${pkgver}_amd64.deb::https://github.com/opengrimoire/ganbaru/releases/download/app-v${pkgver}/ganbaru_${pkgver}_amd64.deb")
sha256sums_x86_64=('1840663a89328452ece07955954cba50a40f44067ef2146e322021a3f8d1ad0d')
noextract=("ganbaru_${pkgver}_amd64.deb")

prepare() {
  bsdtar -xf "ganbaru_${pkgver}_amd64.deb"
}

package() {
  bsdtar -xf data.tar.* -C "$pkgdir"

  rm -rf "$pkgdir/usr/lib/ganbaru/package-repo"
  rm -f "$pkgdir/usr/lib/ganbaru/ganbaru-package-update"
  rmdir "$pkgdir/usr/lib/ganbaru" 2>/dev/null || true
  rmdir "$pkgdir/usr/lib" 2>/dev/null || true
}
