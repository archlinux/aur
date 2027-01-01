pkgname=vllm-sr
pkgver=0.5.0
pkgrel=1
pkgdesc="CLI and local stack orchestration for vLLM Semantic Router"
arch=(any)
url="https://github.com/vllm-project/semantic-router"
license=('Apache-2.0')
depends=(python python-click python-yaml python-jinja python-requests
         python-jsonschema python-pydantic python-typing_extensions
         python-huggingface-hub)
optdepends=('docker: run the router stack (vllm-sr serve)'
            'podman: container runtime alternative')
makedepends=(python-installer)
source=("$url/releases/download/v$pkgver/vllm_sr-$pkgver-py3-none-any.whl")

 package() {
  python -m installer --destdir="$pkgdir" "$srcdir"/vllm_sr-$pkgver-py3-none-any.whl
 }

sha256sums=('9445530e644bd63b942d0ccadf31720db0dbf198a8b92d2ee89c7ba6331a43e8')
