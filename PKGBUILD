# Maintainer: qubeck <qubeck [AT] disroot [DOT] org>
# Contributor: 0fflineuser <0fflineuser [AT] cock [DOT] li>

pkgname=python-marker-pdf
_name=${pkgname#python-}
pkgver=2.2.1
pkgrel=1
pkgdesc='Convert documents to markdown, JSON, chunks, and HTML quickly and accurately'
arch=(any)
url='https://github.com/datalab-to/marker'
license=(Apache-2.0)
depends=(
  python
  python-anthropic
  python-beautifulsoup4
  python-click
  python-dotenv
  python-filetype
  python-ftfy
  python-google-genai
  python-indra-ocr
  python-markdown2
  python-markdownify
  python-numpy
  python-openai
  python-pdftext
  python-pillow
  python-psutil
  python-pydantic
  python-pydantic-settings
  python-pypdfium2
  python-rapidfuzz
  python-regex
  python-requests
  python-scikit-learn
  python-surya-ocr
  python-tqdm
)
makedepends=(
  git
  python-build
  python-hatchling
  python-installer
)
checkdepends=(
  python-pytest
  python-pytest-mock
  python-datasets
  python-mammoth
  python-openpyxl
  python-pptx
  python-ebooklib
  python-weasyprint
  python-fastapi
  python-python-multipart
  uvicorn
)
optdepends=(
  'python-ebooklib: EPUB input'
  'python-mammoth: DOCX input'
  'python-openpyxl: XLSX input'
  'python-pptx: PPTX input'
  'python-weasyprint: HTML input'

  'python-fastapi: FastAPI API backend for marker_server and marker_gui'
  'python-python-multipart: Multipart file uploads to the FastAPI server'
  'uvicorn: ASGI server for the FastAPI backend'
  'python-streamlit: Legacy Streamlit interface'

  'ollama: Local Ollama inference service for LLM-assisted conversion'

  'docker: Run the Surya vLLM inference backend in a container (NVIDIA GPU)'
  'llama-cpp: Local llama.cpp inference server (llama-server)'
  'nvidia-container-toolkit: NVIDIA GPU support for Docker-based vLLM inference'
)
source=("${_name//-/_}::git+${url}.git#tag=v${pkgver}")
sha256sums=('5d2d325ec53a8a1dec39159122d7b280e0a55290591f9792224d4b13d83c20f8')

build() {
  cd "${_name//-/_}"

  python -m build --wheel --no-isolation
}

check() {
  cd "${_name//-/_}"

  touch tests/__init__.py

  python -m venv --system-site-packages test-env
  test-env/bin/python -m installer dist/*.whl
  PATH="${PWD}/test-env/bin:${PATH}" \
    test-env/bin/python -P -m pytest -vvv
}

package() {
  cd "${_name//-/_}"

  python -m installer --destdir="${pkgdir}" --prefix=/usr dist/*.whl
}
