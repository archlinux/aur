# Maintainer: Matt M <numbernine dot archlinux at complexnumber dot net>

pkgname=diffoci-bin
_pkgname=diffoci
pkgver=0.2.0
pkgrel=1
pkgdesc="diff for Docker and OCI container images"
arch=('x86_64')
url="https://github.com/reproducible-containers/diffoci"
license=("Apache-2.0")
conflicts=()
provides=()
source=("${_pkgname}-v${pkgver}.linux-amd64::https://github.com/reproducible-containers/diffoci/releases/download/v${pkgver}/${_pkgname}-v${pkgver}.linux-amd64")

sha256sums=('0afca36a816e9c6615d36b15c589c0842d84b47d6fccb56d2fb30afbf1648e4a')

package() {
  install -Dm755 "$srcdir/${_pkgname}-v${pkgver}.linux-amd64" "$pkgdir/usr/bin/diffoci"
}
