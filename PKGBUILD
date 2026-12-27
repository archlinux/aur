# Maintainer: Ryan Petris <ryan@petris.net>

pkgname=ignorefs
pkgver=1.0.3
pkgrel=1
arch=('x86_64')
pkgdesc="FUSE filesystem that hides/ignores files and directories based on an ignore file."
url="https://github.com/ryanpetris/ignorefs"
license=('LGPL')
makedepends=('python-setuptools')
depends=('python-fuse' 'python-pathspec')
source=("${pkgname}-${pkgver}.tar.gz::https://github.com/ryanpetris/ignorefs/archive/v${pkgver}.tar.gz")
b2sums=('e03ec951c3683300c616d6f0809e93898222f849b7e1d74fdcb6e1dd4d7f4d98df343ae5a552aeef89f0c30b423ba3c93f89ddeeea5508b388c762d0719242cd')

build() {
  cd "${pkgname}-${pkgver}"
  python setup.py build
}

package() {
  cd "${pkgname}-${pkgver}"
  python setup.py install --prefix=/usr --root="$pkgdir" --optimize=1
  install -Dm755 "scripts/${pkgname}.sh" "${pkgdir}/usr/bin/${pkgname}"
}
