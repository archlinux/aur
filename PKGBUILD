# Maintainer: Carlos Aznarán <caznaranl@uni.pe>
# Contributor: Fernando Ortiz <nandub+arch@nandub.info>
# Contributor: Markus Kitsinger (SwooshyCueb) <root@swooshalicio.us>
# Contributor: Sergej Pupykin <pupykin.s+arch@gmail.com>
# Contributor: Michal Bozon <michal.bozon__at__gmail.com>
_base=yaml
pkgbase=pypy-${_base}
pkgname=pypy3-${_base}
pkgver=6.0.5
pkgrel=1
pkgdesc="YAML parser and emitter for Python"
arch=(i686 x86_64)
url="https://github.com/${_base}/py${_base}"
license=(MIT)
makedepends=(pypy3-setuptools pypy3-cython)
install=${pkgbase}.install
source=(py${_base}-${pkgver}.tar.gz::${url}/archive/${pkgver}.tar.gz)
sha512sums=('23b6374cef8e53a308220dc0fda64cb8e35003c90a58fecce7eebd19c68497e87791108a19855a04a6c9a09d369176b0065102b59f04f4074e06b6836bb6eea9')

build() {
  cd py${_base}-${pkgver}
  pypy3 setup.py build
}

package_pypy3-yaml() {
  depends=(pypy3 libyaml)
  pkgdesc+=" for Pypy 3"

  cd py${_base}-${pkgver}
  pypy3 setup.py install --prefix=/opt/pypy3 --root="${pkgdir}" --optimize=1
  install -Dm 644 LICENSE -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
