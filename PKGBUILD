# Maintainer: Mohamed Amine Zghal (medaminezghal) <medaminezghal at outlook dot com>

_name=dapr
_durabletaskver=0.16.0
pkgname=python-$_name
pkgver=1.19.1
pkgrel=1
pkgdesc='The official release of Dapr Python SDK.'
arch=('any')
url='https://github.com/dapr/python-sdk'
license=('Apache-2.0')
depends=('python'
         'python-protobuf'
         'python-grpcio'
         'python-grpcio-status'
         'python-aiohttp'
         'python-dateutil'
         'python-typing_extensions')
makedepends=('python-hatchling'
             'python-build'
             'python-installer')
checkdepends=('python-opentelemetry-sdk'
              'python-httpx'
              'python-cryptography'
              'python-flask'
              'python-pytest'
              'python-pytest-asyncio'
              'python-pydantic'
              'python-fastapi'
              'python-cloudevents'
              'python-langgraph'
              'python-ulid'
              'python-msgpack'
              'python-strands-agents'
              'python-openai'
              'python-langchain-core'
              'python-boto3'
              'python-azure-storage-blob'
              'python-azure-identity'
              'python-psycopg'
              'python-pinecone'
              'python-azure-search-documents'
              'go')
optdepends=('uvicorn: fastapi'

            'python-langchain: langgraph'

            'python-unstructured: rag-unstructured'
            'python-docx: rag-unstructured'
            'python-markdown: rag-unstructured'
            'python-google-cloud-vision: rag-unstructured'
            'python-pdf2image: rag-unstructured'
            'python-pdfminer: rag-unstructured'
            'python-pi-heif: rag-unstructured'
            'python-pikepdf: rag-unstructured'
            'python-pypdf: rag-unstructured'
            'python-unstructured-inference: rag-unstructured'
            'python-unstructured-pytesseract: rag-unstructured')
source=("$_name-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz"
        "durabletask-go-$_durabletaskver.tar.gz::https://github.com/dapr/durabletask-go/archive/refs/tags/v$_durabletaskver.tar.gz")
sha256sums=('a9b1cec0a815075f0465deba33d4f6eae46f842bc73130ae79f29f91d005882f'
            'eaf9d905b1538d8625f9101192a7e8bbd3d3dd821c56a189a54c7a7ae41cf127')

prepare() {
  cd "python-sdk-$pkgver"
  # python-pinecone 11 renamed the errors raised when the connection fails, which are worth a retry
  sed -i "s/'MaxRetryError', 'TimeoutError'/'MaxRetryError', 'TimeoutError', 'PineconeConnectionError', 'PineconeTimeoutError'/" dapr/ext/rag/vector_stores/pinecone.py
}

build() {
  cd "python-sdk-$pkgver"
  python -m build --wheel --no-isolation
}

check() {
  cd "python-sdk-$pkgver"
  export GOPATH="$srcdir"/go
  export GOFLAGS='-mod=readonly -modcacherw'
  local pytest_options=(
    -vv
    --disable-warnings
    --import-mode=importlib
    --ignore=tests/integration
    --ignore=tests/examples
  )
  python -m venv --system-site-packages test-env
  test-env/bin/python -m installer dist/*.whl
  go -C "../durabletask-go-$_durabletaskver" build -o durabletask-go .
  "../durabletask-go-$_durabletaskver/durabletask-go" &> durabletask-go.log &
  local server_pid=$!
  test-env/bin/python -P -m pytest "${pytest_options[@]}" tests || { kill "${server_pid}"; return 1; }
  kill "${server_pid}"
}

package() {
  cd "python-sdk-$pkgver"
  python -m installer --destdir="$pkgdir" dist/*.whl
}
