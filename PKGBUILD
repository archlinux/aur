# Maintainer: Dmitriy Geels <dmitriy dot geels at gmail dot com>
# Contributor: enihcam <enihcam@archlinux.us>

pkgname=python-llama-index-embeddings-openai
pkgver=0.8.0
pkgrel=1
pkgdesc="llama-index embeddings OpenAI integration"
arch=('any')
url="https://github.com/run-llama/llama_index"
license=('MIT')
makedepends=('python-build' 'python-installer' 'python-wheel' 'python-hatchling')
depends=('python>=3.11' 'python-openai>=1.1.0' 'python-llama-index-core>=0.13.0' 'python-llama-index-core<0.15')
source=("llama_index_embeddings_openai-$pkgver.tar.gz::https://files.pythonhosted.org/packages/9f/a7/d4f4a6fa56d2ca9c51de77b4892c1c1232e6d503f879c2197a4939215897/llama_index_embeddings_openai-$pkgver.tar.gz")
sha256sums=('752154841505cbe35fabfc90eae2703f541bb672a4e14e282b92c0d58673d2ad')

build() {
    cd "$srcdir/llama_index_embeddings_openai-$pkgver"
    python -m build --wheel --no-isolation
}

package() {
    cd "$srcdir/llama_index_embeddings_openai-$pkgver"
    python -m installer --destdir="$pkgdir" dist/*.whl
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
