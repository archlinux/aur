# Maintainer: Julien Virey <julien.virey+aur@gmail.com>

pkgname=ansible-mitogen
pkgver=0.0.1
pkgrel=1
pkgdesc="Fast connection strategy for Ansible - symlink from mitogen"
url='https://github.com/mitogen-hq/mitogen'
arch=(any)
license=(0BSD)
install=symlink-mitogen-strategy
depends=(python ansible-core mitogen)
source=(LICENSE)

sha256sums=('7056c04df17a4e0f0bac9f787f347c9cd892cee6323d1c89528090afd0b934a3')

package() {
  install -Dm 644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname"
}

# vim:set ts=2 sw=2 et:
