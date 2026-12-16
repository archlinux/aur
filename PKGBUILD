# Maintainer: taotieren <admin@taotieren.com>

pkgname=python-fh-tool-cli
_name=${pkgname#python-}
pkgver=0.2.9
pkgrel=3
pkgdesc="A Python CLI for locally managing FiberHome fh_tool interfaces"
provides=(${pkgname})
conflicts=(${pkgname})
arch=('any')
url="https://github.com/gxxk-dev/fh_tool-cli"
_pydeps=(
    click
    cryptography
    requests
    rich
)
depends=(
    'python'
    "${_pydeps[@]/#/python-}"
)
makedepends=(
    git
    'python-build'
    'python-installer'
    'python-setuptools'
    'python-wheel'
)
# checkdepends=(
#     jefferson # AUR
#     proot # AUR
#     python-pytest
#     python-ubi-reader # AUR
#     squashfs-tools
#     qemu-user-static
# )
optdepends=(
    'inetutils: A collection of common network programs'
)
license=('AGPL-3.0-or-later')
source=("${_name}::git+${url}.git#tag=v$pkgver")
sha256sums=('1f07c9d47e09f09eb340d6688bd93ead63f651435a53780a64482fa8059b5bf1')

prepare() {
    git -C "${srcdir}/${_name}" clean -dfx
}

build() {
    cd "${srcdir}/${_name}"
    python -m build --wheel --no-isolation
}

# check() {
# 	cd "${srcdir}/${_name}"
	
#     export PYTHONPATH="${srcdir}/${_name}/src${PYTHONPATH:+:${PYTHONPATH}}"
# 	pytest -x
# }

package() {
    cd "${srcdir}/${_name}"
    python -m installer --destdir="${pkgdir}" dist/*.whl
    install -vDm0644 *.md -t "${pkgdir}/usr/share/doc/${pkgname}/"
    # install -Dm0644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
