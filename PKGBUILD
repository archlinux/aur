# Maintainer: Smoolak <smoolak@gmail.com>

pkgname=python-feetech-servo-sdk
pkgver=1.0.0
pkgrel=1
pkgdesc="Serial protocol and synchronized control for Feetech servos"
arch=('any')
url="https://github.com/Adam-Software/FEETECH-Servo-Python-SDK"
license=('Unlicense')
depends=(python python-pyserial)
makedepends=(python-build python-installer python-wheel python-setuptools)
source=("$pkgname-$pkgver.tar.gz::https://github.com/Adam-Software/FEETECH-Servo-Python-SDK/archive/refs/tags/v.1.0.0.tar.gz")
sha256sums=('70399bd0770c9f90ae6592cda6ee61930f3ef78966a081c6f60a35b1ff1b8e8e')

build() {
  cd Feetech-Servo-SDK-v.1.0.0
  python -m build --wheel --no-isolation
}

check() {
  local site="$srcdir/check/usr/lib/python$(python -c 'import sys; print("%d.%d" % sys.version_info[:2])')/site-packages"
  python -m installer --destdir="$srcdir/check" Feetech-Servo-SDK-v.1.0.0/dist/*.whl
  export PYTHONPATH="$site"
  python -P - <<'PY'
from scservo_sdk.group_sync_write import GroupSyncWrite
from scservo_sdk.port_handler import PortHandler
from unittest.mock import Mock
port = PortHandler('/dev/null')
protocol = Mock()
group = GroupSyncWrite(port, protocol, 42, 2)
assert group.addParam(1, [0, 2])
assert not group.addParam(1, [1, 2])
assert group.addParam(3, [8, 0])
group.txPacket()
protocol.syncWriteTxOnly.assert_called_once_with(port, 42, 2, [1, 0, 2, 3, 8, 0], 6)
PY
}

package() {
  cd Feetech-Servo-SDK-v.1.0.0
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname"
}
