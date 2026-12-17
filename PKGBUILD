# Maintainer: Smoolak <smoolak@gmail.com>

pkgname=python-opentelemetry-exporter-prometheus
_distname=opentelemetry-exporter-prometheus
_release=1.46.2
pkgver=0.67b2
pkgrel=1
pkgdesc='Prometheus metric exporter for OpenTelemetry'
arch=('any')
url='https://github.com/open-telemetry/opentelemetry-python'
license=('Apache-2.0')
depends=(
  'python-opentelemetry-api'
  'python-opentelemetry-sdk>=1.46.1'
  'python-opentelemetry-sdk<1.47'
  'python-prometheus_client')
makedepends=(
  'python-build'
  'python-hatchling'
  'python-installer')
checkdepends=(
  'python-asgiref'
  'python-opentelemetry-test-utils'
  'python-py-cpuinfo'
  'python-pytest'
  'python-wrapt')
source=("$pkgname-$_release.tar.gz::$url/archive/refs/tags/v$_release.tar.gz")
sha256sums=('d4404a181af772710b86157243f5d8b18d700269b8c06e8174f7bfde006e1585')

prepare() {
  # The exporter implementation and SDK metrics code are unchanged from 1.46.1.
  sed -i 's/opentelemetry-sdk ~= 1.46.2/opentelemetry-sdk ~= 1.46.1/' \
    "opentelemetry-python-$_release/exporter/$_distname/pyproject.toml"
}

build() {
  cd "opentelemetry-python-$_release/exporter/$_distname"
  python -m build --wheel --no-isolation
}

check() {
  cd "opentelemetry-python-$_release/exporter/$_distname"
  local _check="$srcdir/check-install"
  local _site
  rm -rf "$_check"
  python -m installer --destdir="$_check" dist/*.whl
  _site="$(python -c 'import sysconfig; print(sysconfig.get_path("purelib"))')"
  cd "$srcdir"
  PYTHONPATH="$_check$_site" python -m pytest -vv --capture=no \
    --import-mode=importlib \
    "opentelemetry-python-$_release/exporter/$_distname/tests"
}

package() {
  cd "opentelemetry-python-$_release/exporter/$_distname"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
