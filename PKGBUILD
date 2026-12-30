# Maintainer: Tom Hacohen <tom@stosb.com>

pkgname=python-etebase
_pkgname=${pkgname}
pkgver=0.33.0
pkgrel=1
pkgdesc="Etebase Python library"
arch=(x86_64)
url="https://github.com/etesync/etebase-py"
license=('BSD-3-Clause')
depends=('glibc' 'gcc-libs' 'openssl' 'python' 'python-msgpack')
makedepends=('cargo' 'git' 'python-build' 'python-installer' 'python-maturin')
source=(
	"${_pkgname}::git+https://github.com/etesync/etebase-py.git#tag=v$pkgver"
	"0001-Link-against-system-openssl.patch"
)
sha256sums=('8ec8f280452265712248044af607ca68cbcd2f5aa4c180d67469208b33c05773'
            'c4daa999fd9d261f40c45a354ffbb67f8daa4e2cf8203a4b79e1b4187595ccf5')

prepare() {
	cd "$_pkgname"

    git apply ../0001-Link-against-system-openssl.patch

	cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "${_pkgname}"

  if check_option "debug" "y"; then
    export MATURIN_PEP517_ARGS="--profile dev"
  fi

  python -m build --wheel --no-isolation
}

package() {
  cd "${_pkgname}"
  python -m installer --destdir="$pkgdir" dist/*.whl

  install -D -m644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -t "${pkgdir}/usr/share/doc/${pkgname}" \
    -vDm644 README.md
}
