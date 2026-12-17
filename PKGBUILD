# Maintainer: Ben Copeland <ben@copeland.me.uk>
pkgname=labgrid
pkgver=26.1
pkgrel=1
pkgdesc="Embedded board control library and tools for development, testing and installation"
arch=('any')
url="https://github.com/labgrid-project/labgrid"
license=('LGPL-2.1-or-later')
depends=('python' 'python-attrs' 'python-grpcio' 'python-grpcio-reflection' 'python-protobuf' 'python-jinja'
         'python-pexpect' 'python-pyserial' 'python-pytest' 'python-pyudev' 'python-pyusb' 'python-yaml'
         'python-requests' 'python-xmodem')
makedepends=('python-build' 'python-installer' 'python-setuptools' 'python-setuptools-scm' 'python-wheel')
checkdepends=('python-pytest-mock' 'python-pytest-dependency' 'python-pytest-asyncio' 'python-psutil')
optdepends=('laam: Linaro Automation Appliance support'
            'python-gobject: USB audio, network interface and udisks2 agents'
            'python-packaging: Tapo power switches'
            'python-pysnmp: SNMP power switches'
            'python-paho-mqtt: MQTT support'
            'python-docker: Docker driver')
provides=('python-labgrid')
source=("https://files.pythonhosted.org/packages/source/l/labgrid/labgrid-$pkgver.tar.gz")
sha256sums=('9c452b21304d18f1d23649f6d2e5afe8c35be826fb9a16a4976c4b627c777515')

build() {
  cd "$pkgname-$pkgver"
  python -m build --wheel --no-isolation
}

check() {
  cd "$pkgname-$pkgver"
  if python -c 'import grpc_reflection, xmodem' 2>/dev/null; then
    PYTHONPATH="$PWD" pytest -q -p no:cacheprovider tests
  fi
}

package() {
  cd "$pkgname-$pkgver"
  python -m installer --destdir="$pkgdir" dist/*.whl
}
