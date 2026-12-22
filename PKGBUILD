# Maintainer: arvids <arvids at arvids dot net>

pkgname=prometheus-mqtt-exporter
_name=mqtt-exporter
pkgver=1.13.1
pkgrel=1
pkgdesc='Generic MQTT Prometheus exporter for IoT devices (zigbee2mqtt, ESPHome, Z-Wave and others)'
arch=('any')
url='https://github.com/kpetremann/mqtt-exporter'
license=('MIT')
depends=('python' 'python-paho-mqtt' 'python-prometheus_client')
makedepends=('python-build' 'python-installer' 'python-uv-build')
checkdepends=('python-pytest' 'python-pytest-mock')
backup=("etc/conf.d/$pkgname")
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz"
        "$pkgname.service"
        "$pkgname.conf")
sha256sums=('0c0c75ffbfa8b087d1d1da274919987ab024a14c7a6e07385ee541824c626347'
            '78f611bad253cc5ce34d4b1380deba7a4ce5dc72a961c51e6abc5750edd9356b'
            '0df9aaa76ce41dcd2011e7d5d9e1718fc6dbba488633f8bb63552a6f9c92b64f')

build() {
  cd "$_name-$pkgver"
  python -m build --wheel --no-isolation
}

check() {
  cd "$_name-$pkgver"
  python -m venv --system-site-packages test-env
  test-env/bin/python -m installer dist/*.whl
  # These two tests fail randomly upstream: they pass a Mock as MQTTv5 properties
  test-env/bin/python -m pytest tests \
    --deselect tests/functional/test_expose_metrics.py::test_expose_metrics__default \
    --deselect tests/functional/test_expose_metrics.py::test_expose_metrics__default_client_set_exposed
}

package() {
  cd "$_name-$pkgver"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"
  install -Dm644 README.md -t "$pkgdir/usr/share/doc/$pkgname/"
  install -Dm644 "$srcdir/$pkgname.service" -t "$pkgdir/usr/lib/systemd/system/"
  install -Dm644 "$srcdir/$pkgname.conf" "$pkgdir/etc/conf.d/$pkgname"
}
