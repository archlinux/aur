# Maintainer: lucas007 <lucaszhou007@163.com>
# Contributor: envolution

# gguf (GGUF metadata/export): AUR python-gguf adopted by lucas007 on
# 2026-12-28. Converted from a local shadow package into the real AUR package:
# lilac checks PyPI and pushes updates to AUR. Installs the PyPI wheel so it
# also resolves in the official-repos-only chroot for unsloth-rocm-git Studio.
pkgname=python-gguf
_name=gguf
pkgver=0.19.0
pkgrel=1
pkgdesc='Read and write ML models in GGUF (GGML Universal File) format'
arch=('any')
url='https://github.com/ggml-org/gguf-py'
license=('MIT')
depends=('python' 'python-numpy' 'python-yaml' 'python-requests'
         'python-tqdm' 'python-sentencepiece')
optdepends=('python-transformers: LlamaHfVocab tokenizer conversion'
            'python-mistral-common: Mistral tokenizer conversion'
            'pyside6: gguf-editor-gui')
makedepends=('python-installer')
source=("${_name}-0.19.0-py3-none-any.whl::https://files.pythonhosted.org/packages/b3/bb/d71d6da82763528c2c2ed6b59a9d6142c6595545a4c448e2085d155e88c2/gguf-0.19.0-py3-none-any.whl")
sha512sums=('6a48f97957bd06308fc310b5cdf01cf57e5c8723964f77df738a1aff6f78256f97c32d8dbc53465bb77c52a39a751f86e1de112bc1795fc3718cc1591976dbed')

package() {
  python -m installer --destdir="$pkgdir" \
    "$srcdir"/"${_name}-${pkgver}-py3-none-any.whl"
  install -Dm644 /dev/stdin "$pkgdir/usr/share/licenses/$pkgname/LICENSE" < <(
    bsdtar -xOf "$srcdir"/"${_name}-${pkgver}-py3-none-any.whl" '*/LICENSE'
  )
}
