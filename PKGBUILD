# Maintainer: Daniel Kozak <kozzi11@gmail.com>
#
pkgname=python-mistralai-vibe-harness
_pkgname=mistralai_vibe_harness
pkgver=0.1.56
pkgrel=1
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
    "https://files.pythonhosted.org/packages/1b/0b/52cee98db58e4eab909c3fece9624feb263498ccbf0f46e8054b06b9d9aa/${_pkgname}-${pkgver}.tar.gz"
)
b2sums=('dd8340c902b64d3b929c75249372f3849ab41d4f0fa3f57e8647350b755da5bf174144132ae98b46fa98122f1a33234a7b258ce3c4ba34ef640247aea50dca69')

build() {
    cd "$srcdir/${_pkgname}-${pkgver}"
    maturin build --release --locked --out dist
}

package() {
    cd "$srcdir/${_pkgname}-${pkgver}"
    python -m installer --destdir="$pkgdir" dist/*.whl
    install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname"
}
