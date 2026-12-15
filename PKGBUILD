# Maintainer: BananaBrother77 <bananabrother77@coritan.gg>
pkgname='bananadashboard-bin'
_pkgver='0.3.1'
pkgver='0.3.1'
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
source_x86_64=("bananadashboard_0.3.1_x86_64.tar.gz::https://github.com/BananaBrother77/BananaDashboard/releases/download/v${_pkgver}/bananadashboard_${_pkgver}_x86_64.tar.gz")
sha512sums_x86_64=('c00559a41ac4c9ec496b2e06452b10f484662ef6048b31f995bec9f4a59db9f54ffe411a5da806b6e1f6c730ced5e6ebff9b53443b3017996e9c4c9b2462f30f')

package() {
  cp -a "$srcdir/data/." "$pkgdir/"
}
