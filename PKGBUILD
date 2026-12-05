# Maintainer: qubeck <qubeck [AT] disroot [DOT] org>
# Contributor: 0fflineuser <0fflineuser [AT] cock [DOT] li>

pkgname=python-surya-ocr
_name=${pkgname#python-}
pkgver=0.24.1
pkgrel=1
pkgdesc='OCR, layout analysis, reading order, and table recognition in 90+ languages'
arch=(any)
url='https://github.com/datalab-to/surya'
license=(Apache-2.0)
depends=(
  python
  'python-beautifulsoup4>=4.12.0'
  'python-click>=8.1.8'
  'python-dotenv>=1.0.0'
  'python-filelock>=3.16.0'
  'python-filetype>=1.2.0'
  'python-httpx>=0.27.0'
  'python-huggingface-hub>=0.34.0'
  'python-numpy>=1.26.0'
  'python-openai>=1.55.0'
  'python-pillow>=10.2.0'
  'python-platformdirs>=4.3.6'
  'python-pydantic>=2.5.3'
  'python-pydantic-settings>=2.1.0'
  'python-pypdfium2>=4.18.0'
  'python-tqdm>=4.66.0'
)
makedepends=(
  git
  python-build
  python-hatchling
  python-installer
)
checkdepends=(
  git
  python-pytest
)
optdepends=(
  'docker: for running the NVIDIA/vLLM inference backend'
  'podman: alternative container runtime for the NVIDIA/vLLM inference backend'
  'nvidia-container-toolkit: for exposing NVIDIA GPUs to the vLLM container'
  'llama-cpp: for local inference through llama-server'
  'python-pytorch>=2.4.0: for the optional GGUF/MLX model-building utilities'
  'python-transformers>=4.45.0: for the optional GGUF/MLX model-building utilities'
)
source=("${_name}::git+${url}.git#tag=v${pkgver}")
sha512sums=('fce606b13382bf18620a7cbdc5d14cba7ffc3c7b065048de09395c881c85b57ac78d2f0b1a0f3f26c6c2b0b5a9350dcb9c30d8c204c7648c2a962611a21d913a')
b2sums=('a101fc90fb1c134be61866059dbe542a3140e127845b955351856597b61672fe9e7d9f762fb14997954653bccf23cdd6633e706bc9f5baac0da9861c2e506004')

build() {
  cd "${_name}"

  python -m build --wheel --no-isolation
}

check() {
  cd "${_name}"

  python -m venv --system-site-packages test-env
  test-env/bin/python -m installer dist/*.whl
  PATH="${PWD}/test-env/bin:${PATH}" \
    test-env/bin/python -P -m pytest
}

package() {
  cd "${_name}"

  python -m installer --destdir="${pkgdir}" dist/*.whl
}
