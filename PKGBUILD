# Maintainer: Daniel Kozak <kozzi11@gmail.com>
#
pkgname=python-mistralai-otel-observability
_pkgname=mistralai_otel_observability
pkgver=0.6.1
pkgrel=1
pkgdesc="OTLP-first Mistral AI observability SDK"
arch=('any')
url="https://pypi.org/project/mistralai-otel-observability/"
license=('Apache-2.0')
depends=(
    'python'
    'python-opentelemetry-api'
    'python-opentelemetry-sdk'
    'python-opentelemetry-exporter-otlp-proto-http'
)
makedepends=(
    'python-build'
    'python-installer'
    'python-hatchling'
    'python-uv-dynamic-versioning'
)
optdepends=(
    'python-opentelemetry-exporter-otlp-proto-grpc: OTLP/gRPC exporter support'
    'python-mistralai: Mistral SDK response adapters'
)

source=(
    "https://files.pythonhosted.org/packages/7c/e8/69ba3274a38cfb43b4c521d7fed8d4126f5aa347d046c111653841511de3/${_pkgname}-${pkgver}.tar.gz"
)
b2sums=('9c8517a485dfa3ba3a82eac7a97bb5841b354e223d363521576c7903a48c1e9e69526dcb4cdbe3043b99a1473023442695f69a1a144c1725952de99e7853c251')

build() {
    cd "$srcdir/${_pkgname}-${pkgver}"
    python -m build --wheel --no-isolation
}

package() {
    cd "$srcdir/${_pkgname}-${pkgver}"
    python -m installer --destdir="$pkgdir" dist/*.whl
    install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname"
}
