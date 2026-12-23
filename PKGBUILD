# Maintainer: Daniel Kozak <kozzi11@gmail.com>
#
pkgname=python-mistralai-vibe-harness
_pkgname=mistralai_vibe_harness
pkgver=0.1.53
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

source=(
    "https://files.pythonhosted.org/packages/b9/d3/d0f7801396f4d80d6dd9e5b2e44c952e3ac8f35019188414ba1723cc6fc9/${_pkgname}-${pkgver}.tar.gz"
)
b2sums=('91dc92d8492e0587ea3500688a95f586242e013b0d2ec14bf70e74199b0ffe7c2489b6b30c8783f74bbfdf48b3a8e6ff024c343946fcd2dbc1c51feca7c72215')

build() {
    cd "$srcdir/${_pkgname}-${pkgver}"
    maturin build --release --locked --out dist
}

package() {
    cd "$srcdir/${_pkgname}-${pkgver}"
    python -m installer --destdir="$pkgdir" dist/*.whl
    install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname"
}
