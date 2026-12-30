# Maintainer: Daniel Kozak <kozzi11@gmail.com>
#
pkgname=python-mistralai-vibe-harness
_pkgname=mistralai_vibe_harness
pkgver=0.1.55
pkgrel=2
pkgdesc="Mistral Vibe Harness runtime & bindings"
arch=('x86_64' 'aarch64')
url="https://pypi.org/project/mistralai-vibe-harness/"
license=('Apache-2.0')
depends=(
    'python'
    'python-httpx'
    'python-jsonpatch'
    'python-mcp'
    'python-mistralai'
    'python-pydantic'
    'python-yaml'
    'python-structlog'
    'python-tenacity'
)
makedepends=(
    'maturin'
    'python-installer'
    'rust'
)

options+=(!debug)

source=(
    "https://files.pythonhosted.org/packages/a9/5e/e8bdf94e1bf80749b8a53d4f01e01001d726b7c0caeced382aea5ba0ed87/${_pkgname}-${pkgver}.tar.gz"
)
b2sums=('bb94d4c7b9ec4dd6b4d21765f8eeaa93261646a0b4e8c05d1c5c600a682de57c05d4d72c7cdcf3e9a53c9376efbc0287b923b2a7da3982a1509268dfe9c465f3')

build() {
    cd "$srcdir/${_pkgname}-${pkgver}"
    maturin build --release --locked --out dist
}

package() {
    cd "$srcdir/${_pkgname}-${pkgver}"
    python -m installer --destdir="$pkgdir" dist/*.whl
    install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname"
}
