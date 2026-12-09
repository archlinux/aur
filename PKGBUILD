# Maintainer: giver <giverc139@gmail.com>

_pyname=angr
pkgname=python-${_pyname}
pkgver=10.0.6
pkgrel=1
pkgdesc='A powerful and user-friendly binary analysis platform'
url='https://github.com/angr/angr'
license=('BSD')
arch=('any')
depends=(
  'python'
  'python-cxxheaderparser'
  'python-gitpython'
  'python-angr-data'
  'python-archinfo'
  'python-cachetools'
  'python-capstone'
  'python-cffi'
  'python-cle'
  'python-lmdb'
  'python-msgspec'
  'python-mulpyplexer'
  'python-networkx'
  'python-protobuf'
  'python-psutil'
  'python-pycparser>=3.12'
  'python-platformdirs'
  'python-pydemumble'
  'python-pypcode'
  'python-pyvex'
  'python-rich'
  'python-sortedcontainers'
  'python-typing_extensions'
  'python-z3-solver'
)
optdepends=(
  'python-sqlalchemy: angrdb support'
  'python-keystone: keystone support'
  'python-opentelemetry-api: telemetry support'
  'python-unicorn: unicorn support'
)
makedepends=(
  'gcc'
  'make'
  'python-build'
  'python-grpcio-tools'
  'python-installer'
  'python-setuptools'
  'python-setuptools-rust'
  'python-wheel'
)
checkdepends=(
  'python-pytest'
  # 'python-fastmcp'
)
source=("${url}/archive/v${pkgver}/${pkgname}-${pkgver}.tar.gz"
        "angr-pycparser-3.12.patch::${url}/commit/9411b1b87d077d6ab954b0f7e433dc8f466a4857.patch")
sha512sums=('6a7afaaf4eee72fb695c863cd6dbe361aef33960be64c31bb7345f48e5d511b54ee4043eb6fd49942e4e067b0d09ac6e53de6a41ab66f6ad5819305ddcae9c8d'
            '0cdf1a9f465b0fd79838e0797b6363cb913df3cd75ba4e00224dde7732c0212b6e06c7fdfc929d1ea8fc82f7dbd43eebce4abda12a0d664cead3608d27d1f5cc')
b2sums=('baccf1fd008027ee877dcf9823e636089f3dc7d010009e8459d9005e5862088fecb06741d62a15e38517f0fbc06ac3c7035619794f4d5f5ac5ab7f3af3b6574d'
        '5319af0264342fa5e88f6d38a6eba840691f5b7386d211eeba812dcc1ce3e32c6614da7b6ee51f2b113b20b6e76b57db1e4cb85bdb394bea5a8c195f235a0987')

prepare() {
  # Fix python-pycparser compatibility
  patch -d "${_pyname}-${pkgver}" -Np1 < "${srcdir}/angr-pycparser-3.12.patch"
  # we don't support version pinning
  sed -e 's/==/>=/g' -i "${_pyname}-${pkgver}/pyproject.toml"
  # we don't support post-release and developmental-release
  sed -e 's/\.\(post\|dev\)[0-9]*//g' -i "${_pyname}-${pkgver}/pyproject.toml"
  # Fix libz3.so path
  sed -e '/^import ctypes$/aimport ctypes.util' -e '/^def load() -> ctypes\.CDLL:$/,$s%return ctypes\.CDLL(\(.*\))%return ctypes.CDLL((\1) if (\1).exists() else ctypes.util.find_library("z3"))%' -i "${_pyname}-${pkgver}/angr/_z3.py"
}

build() {
  cd "${_pyname}-${pkgver}"
  python -m build --wheel --no-isolation -x
}

check() {
  # curl -LO "https://github.com/angr/binaries/archive/v${pkgver}/binaries-${pkgver}.tar.gz"
  # tar -xf "binaries-${pkgver}.tar.gz"
  # ln -sf "binaries-${pkgver}" binaries
  cd "${_pyname}-${pkgver}"
  python -m venv --clear --system-site-packages test-env
  test-env/bin/python -m installer dist/*.whl
  test-env/bin/python -Ic 'import angr'
  # Full pytest might take a long time
  # test-env/bin/python -Pm pytest tests
}

package() {
  cd "${_pyname}-${pkgver}"
  python -m installer --destdir="${pkgdir}" dist/*.whl
  install -Dm 644 LICENSE -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
