# Maintainer: Locotir <locotir at users dot noreply dot github dot com>

# Installs once: /usr/bin/nexo installs nexo per user on first run with the official install.sh,
# and nexo then updates itself with `nexo update`. This package does not follow nexo releases.
pkgname=nexo-bin
pkgver=20261221
pkgrel=1
_commit=1819d14b62df6efb44754fb684fbbd65da54fab5
pkgdesc='Terminal coding agent for multiple model providers (launcher: installs nexo per user on first run; nexo update updates it)'
arch=('x86_64' 'aarch64')
url='https://github.com/Locotir/nexo'
license=('Apache-2.0')
depends=('curl')
provides=('nexo')
conflicts=('nexo')
install=nexo-bin.install
source=("install-${_commit:0:7}.sh::https://raw.githubusercontent.com/Locotir/nexo/${_commit}/install.sh"
        'nexo')
sha256sums=('f2d815ee9b26183f66fe29b23e4289635567a4469a64b39bd9db93c1e89dcf78'
            'e9b265ca2388530b8dd1abc49f74a34359cb4b05e11531bb27aa01137560000c')

package() {
  install -Dm755 nexo "$pkgdir/usr/bin/nexo"
  install -Dm644 "install-${_commit:0:7}.sh" "$pkgdir/usr/share/nexo-bin/install.sh"
}
