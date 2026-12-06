# Maintainer: Dmitriy Geels <dmitriy dot geels at gmail dot com>
pkgname=python-llama-index-llms-openai-like
pkgver=0.9.0
pkgrel=1
pkgdesc='llama-index LLMs OpenAI-compatible integration'
arch=(any)
url="https://github.com/run-llama/llama_index"
license=(MIT)
depends=('python>=3.11' 'python-llama-index-core>=0.14.3' 'python-llama-index-core<0.15' 'python-llama-index-llms-openai>=0.8' 'python-llama-index-llms-openai<0.10')
makedepends=(python-build python-installer python-wheel python-hatchling)
optdepends=('python-transformers: use Hugging Face tokenizers for model-specific token counts')
_builddir=llama_index_llms_openai_like-$pkgver
source=("$_builddir.tar.gz::https://files.pythonhosted.org/packages/c4/fa/b2aa93945578d2e773699a3eeb2d4e5baa1f644778b005a6be404ae0a2f6/llama_index_llms_openai_like-$pkgver.tar.gz")
sha256sums=('ea0437f81da9f242e054aa2e3529f585dc06b44446139d6f4f790f6c1d7a2d47')

build(){
 cd "$srcdir/$_builddir"
 python -m build --wheel --no-isolation
}

package(){
 cd "$srcdir/$_builddir"
 python -m installer --destdir="$pkgdir" dist/*.whl
 install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
