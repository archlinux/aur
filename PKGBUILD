# Maintainer: rako <m@rako.space>

pkgname=dxfl
pkgver=0.7.2
pkgrel=1
pkgdesc="A CLI tool to manage your Deuxfleurs account."
arch=('any')
url="https://www.npmjs.com/package/dxfl"
license=('EUPL')
depends=('nodejs')
makedepends=('npm')
source=("https://git.deuxfleurs.fr/Deuxfleurs/$pkgname/archive/v$pkgver.tar.gz")
sha512sums=('fefac780728065d2f1727841e37d4f1482b12e75bdb4c5d8b29f08d029aa422be479c5351266b0966c0350403863c93b2cc1a5fdb74ba40901a135ab9135ea74')

prepare() {
	npm pack dxfl
}

package() {
  npm install -g --prefix "${pkgdir}/usr" $pkgname-$pkgver.tgz

  # Non-deterministic race in npm gives 777 permissions to random directories.
  # See https://github.com/npm/cli/issues/1103 for details.
  find "${pkgdir}/usr" -type d -exec chmod 755 {} +

  # npm gives ownership of ALL FILES to build user
  # https://bugs.archlinux.org/task/63396
  chown -R root:root "${pkgdir}"
}
