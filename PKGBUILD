# Maintainer: jagrat7 <https://github.com/jagrat7>

pkgname=argghh-bin
pkgver=0.1.3
pkgrel=1
pkgdesc="AUR helper that asks one question, a port of yay written in Blood"
arch=(x86_64)
url="https://github.com/jagrat7/argghh"
license=(GPL-3.0-or-later MIT)
depends=(glibc git pacman)
optdepends=('sudo: to install and remove packages'
            'base-devel: to build AUR packages')
provides=("argghh=$pkgver")
conflicts=(argghh)
options=(!strip !debug)
source=("$url/releases/download/v$pkgver/argghh-$pkgver-x86_64.tar.gz")
sha256sums=('42db356297cad3c2f431a69335d09fd6187d304842379a57a63aa5be3dea3d9e')

package() {
  cp -r "argghh-$pkgver/usr" "$pkgdir/"
}
