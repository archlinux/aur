# Maintainer: taotieren <admin@taotieren.com>

pkgname=python-coincidence
_name=${pkgname#python-}
pkgver=0.7.0
pkgrel=1
pkgdesc='Helper functions for pytest'
arch=('any')
url='https://github.com/python-coincidence/coincidence'
license=('MIT')
depends=(
  'python'
  python-domdf-python-tools
  'python-pytest'
  'python-pytest-regressions'
  'python-toml'
  'python-typing_extensions'
)
makedepends=(
  'git'
  python-whey
  'python-build'
  'python-license-expression'
  'python-installer'
  'python-wheel'
  'python-setuptools'
)
optdepends=()
source=("${_name}::git+${url}.git#tag=v$pkgver")
sha512sums=('cd611f10939b88fb3e7bc7ceb4a863832cd43b0ad1794a8793671712e05a616adf1d0dd16ba90a34b0fa2e074c0e941fcd2b5c5e9324886b51dc8dac604c71bf')

prepare() {
    git -C "${srcdir}/${_name}" clean -dfx
}

build() {
    cd "${srcdir}/${_name}"
    python -m whey --wheel
}

package() {
    cd "${srcdir}/${_name}"
    python -m installer --destdir="${pkgdir}" dist/*.whl
    install -Dm0644 LICENSE -t "${pkgdir}/usr/share/licenses/${pkgname}/"
}
