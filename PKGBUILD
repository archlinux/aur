# Maintainer: jagrat7 <https://github.com/jagrat7>

pkgname=argghh-bin
pkgver=0.1.2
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
sha256sums=('f948b1776b699de69c41942c40aa3e29d5d2cd1cf092be7488553a296b1cbaec')

package() {
  cp -r "argghh-$pkgver/usr" "$pkgdir/"
}
