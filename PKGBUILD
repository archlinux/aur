# Maintainer: BananaBrother77 <contact@bananabrother77.dev>
pkgname='bananadashboard-bin'
_pkgver='0.3.2'
pkgver='0.3.2'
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
source_x86_64=("bananadashboard_0.3.2_x86_64.tar.gz::https://github.com/BananaBrother77/BananaDashboard/releases/download/v${_pkgver}/bananadashboard_${_pkgver}_x86_64.tar.gz")
sha512sums_x86_64=('7f4000744bb3e15da0e66bc3823e47b06884de286879faee5804d61be26cbb1c0a7e1bf646407dae12286bbbbfc013f4692fc673464e47d2de96e1035f1386f5')

package() {
  cp -a "$srcdir/data/." "$pkgdir/"
}
