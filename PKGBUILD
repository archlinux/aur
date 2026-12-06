# Maintainer: Dmitriy Geels <dmitriy dot geels at gmail dot com>
pkgname=python-llama-index-llms-ollama
pkgver=0.12.0
pkgrel=1
pkgdesc='llama-index LLMs Ollama integration'
arch=(any)
url="https://github.com/run-llama/llama_index"
license=(MIT)
depends=('python>=3.11' 'python-ollama>=0.5.3' 'python-llama-index-core<0.15' 'python-llama-index-core>=0.14.5')
makedepends=(python-build python-installer python-wheel python-hatchling)
_builddir=llama_index_llms_ollama-$pkgver
source=("$_builddir.tar.gz::https://files.pythonhosted.org/packages/0e/8e/611ef85e09aeb24dea347b7330fd12d1c24e40ad2a556f9c4ea450946989/llama_index_llms_ollama-$pkgver.tar.gz")
sha256sums=('813262d539dc8e02facf98e3cc3317c2cb8ae858cfb20ab30a4ad09091e4d0ec')

build(){
 cd "$srcdir/$_builddir"
 python -m build --wheel --no-isolation
}

package(){
 cd "$srcdir/$_builddir"
 python -m installer --destdir="$pkgdir" dist/*.whl
 install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
