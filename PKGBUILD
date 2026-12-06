# Maintainer: Dmitriy Geels <dmitriy dot geels at gmail dot com>
pkgname=python-llama-index-embeddings-ollama
pkgver=0.11.0
pkgrel=1
pkgdesc='llama-index embeddings ollama integration'
arch=(any)
url="https://github.com/run-llama/llama_index"
license=(MIT)
depends=('python>=3.11' 'python-ollama>=0.3.1' 'python-llama-index-core<0.15' 'python-llama-index-core>=0.13.0')
makedepends=(python-build python-installer python-wheel python-hatchling)
_builddir=llama_index_embeddings_ollama-$pkgver
source=("$_builddir.tar.gz::https://files.pythonhosted.org/packages/aa/06/a1390c70fdff4f1b1b99cf95a88ec92d6ff6248e8f56967a24e484cd650a/llama_index_embeddings_ollama-$pkgver.tar.gz"
        remove-pytest-asyncio-dependency.patch)
sha256sums=('9ff2d834371c0ee124f146b4f81244627d074901a480664624275dc8fedd0ff1'
            'f7dc30a2c58d085e58d992d9271af66dedd59e363a6332dabed503b51659aee5')

prepare(){
 cd "$srcdir/$_builddir"
 patch -Np1 -i "$srcdir/remove-pytest-asyncio-dependency.patch"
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
