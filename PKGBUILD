# Maintainer: Rouven Himmelstein <rouvenhimmelstein@gmail.com>

_pkgname=chwp
pkgname=${_pkgname}-bin
url="https://github.com/RouHim/chwp"
pkgver=1.239.92
pkgrel=2
pkgdesc="Changes the background wallpaper and lockscreen from the command line."
arch=('x86_64')
license=('GPL-3.0-or-later')
provides=('chwp')
conflicts=('chwp')
source=("${_pkgname}-${pkgver}::${url}/releases/download/$pkgver/${_pkgname}-linux-x86-64")
noextract=("${_pkgname}-${pkgver}")
sha256sums=('dea05e56ffb8804dd7a51e4f5ef0574ff307c25b8e3374e9e7b409a50a9a5c60')
options=('!strip')

package() {
    install -Dm0755 "$srcdir/${_pkgname}-${pkgver}" "$pkgdir/usr/bin/${_pkgname}"
}