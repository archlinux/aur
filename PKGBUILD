# Maintainer: Dmitriy Geels <dmitriy dot geels at gmail dot com>
pkgname=python-llama-index-embeddings-openai-like
pkgver=0.5.0
pkgrel=1
pkgdesc='llama-index embeddings OpenAI-compatible integration'
arch=(any)
url="https://github.com/run-llama/llama_index"
license=(MIT)
depends=('python>=3.11' 'python-llama-index-embeddings-openai>=0.6.0' 'python-llama-index-embeddings-openai<0.9')
makedepends=(python-build python-installer python-wheel python-hatchling)
_builddir=llama_index_embeddings_openai_like-$pkgver
source=("$_builddir.tar.gz::https://files.pythonhosted.org/packages/6e/4c/4f2b97873a02d7de0ebf3dddfdb3fd33f2d3b8265fcbd5448870151b0273/llama_index_embeddings_openai_like-$pkgver.tar.gz"
        allow-openai-embeddings-0.8.patch)
sha256sums=('c328ab7b83cf2d90cc5791762cddfd7e7f2c898d1a23cfbc67df471d7c07195e'
            '79a0ae1a80028317653c7a9acc87264d46df0e78a9b996b83c064e94aacab775')

prepare(){
 cd "$srcdir/$_builddir"
 patch -Np1 -i "$srcdir/allow-openai-embeddings-0.8.patch"
}

build(){
 cd "$srcdir/$_builddir"
 python -m build --wheel --no-isolation
}

package(){
 cd "$srcdir/$_builddir"
 python -m installer --destdir="$pkgdir" dist/*.whl
 install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
