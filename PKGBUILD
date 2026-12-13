# Maintainer: BananaBrother77 <bananabrother77@coritan.gg>
pkgname='bananadashboard-bin'
_pkgver='0.3.0'
pkgver='0.3.0'
pkgrel='1'
pkgdesc='A cross-platform desktop utility app'
arch=('x86_64')
url='https://dashboard.bananabrother77.dev/'
license=('LicenseRef-BananaDashboard')
depends=('gtk3' 'webkit2gtk-4.1' 'libsoup3' 'xdg-utils' 'webkit2gtk-4.1' 'gtk3')
optdepends=()
provides=('bananadashboard')
conflicts=('bananadashboard')
replaces=()
# the binaries are already built, makepkg must not strip them or split their debug symbols
options=('!strip' '!debug')
source_x86_64=("bananadashboard_0.3.0_x86_64.tar.gz::https://github.com/BananaBrother77/BananaDashboard/releases/download/v${_pkgver}/bananadashboard_${_pkgver}_x86_64.tar.gz")
sha512sums_x86_64=('1e979937a4de99b226cdd3c83f31244ae64403247e49ff3f6b4e1177c270afc9d85e070673b3b94f2116d2cbd3b8c6560b561513d66c438904bb942e837984ac')

package() {
  cp -a "$srcdir/data/." "$pkgdir/"
}
