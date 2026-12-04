# Maintainer: Julien Virey <julien.virey+aur@gmail.com>

pkgname=ansible-mitogen
pkgver=0.0.1
pkgrel=2
pkgdesc="Fast connection strategy for Ansible - symlink from mitogen"
url='https://github.com/mitogen-hq/mitogen'
arch=(any)
license=(0BSD)
install=symlink-mitogen-strategy
depends=(python ansible-core mitogen)
source=(LICENSE symlink-mitogen-strategy)

sha256sums=('7056c04df17a4e0f0bac9f787f347c9cd892cee6323d1c89528090afd0b934a3'
            'a0c57f291bfd22fc5fbe39f5a53d745bfd3da749595317d09245b7814041b201')

package() {
  install -Dm 644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname"
}

# vim:set ts=2 sw=2 et:
