# Maintainer: qubeck <qubeck [AT] disroot [DOT] org>

pkgname=python-indra-ocr
_name=${pkgname#python-}
pkgver=1.3.1
pkgrel=1
pkgdesc='Fast CPU OCR for PDFs and images using ONNX Runtime'
arch=(any)
url='https://github.com/datalab-to/indra'
license=(Apache-2.0)
depends=(
  python
  python-huggingface-hub
  python-numpy
  python-onnxruntime-cpu
  python-opencv
  python-pypdfium2
)
makedepends=(
  git
  python-build
  python-installer
  python-setuptools
)
checkdepends=(
  python-pytest
  python-pillow
  python-pikepdf
)
optdepends=(
  'python-pytesseract: compare OCR output with Tesseract in the web viewer'
  'tesseract: Tesseract executable for the optional viewer comparison'
)
source=("${_name}::git+${url}.git#tag=v${pkgver}")
sha256sums=('9ba8da8055f9a52bdb476225f29384476520980ab08f0bc110843c9a6bb4ff54')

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
  python -m installer --destdir="${pkgdir}" --prefix=/usr dist/*.whl
}
