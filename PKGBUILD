# Maintainer: Praneeth Ashok Kumar <praneethashok14 at gmail dot com>
pkgname=xboxvirt
pkgver=1.0.2
pkgrel=1
pkgdesc="Use your phone as a virtual Xbox 360 controller over Wi-Fi (web page + uinput, rumble, tilt)"
arch=('any')
url="https://github.com/praneethashok14/xboxvirt"
license=('MIT')
depends=('python' 'python-aiohttp' 'python-evdev' 'python-qrcode' 'python-cryptography' 'iproute2' 'hicolor-icon-theme')
makedepends=('git' 'python-build' 'python-installer' 'python-setuptools' 'python-wheel')
install=xboxvirt.install
source=("$pkgname::git+$url.git#tag=v$pkgver")
sha256sums=('SKIP')

build() {
  cd "$pkgname"
  python -m build --wheel --no-isolation
}

check() {
  cd "$pkgname"
  python -m unittest discover -s tests -t . -v
}

package() {
  cd "$pkgname"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 data/60-xboxvirt-uinput.rules "$pkgdir/usr/lib/udev/rules.d/60-xboxvirt-uinput.rules"
  install -Dm644 data/xboxvirt-modules.conf "$pkgdir/usr/lib/modules-load.d/xboxvirt.conf"
  install -Dm644 data/xboxvirt.service "$pkgdir/usr/lib/systemd/user/xboxvirt.service"
  install -Dm644 data/xboxvirt.desktop "$pkgdir/usr/share/applications/xboxvirt.desktop"
  install -Dm644 data/xboxvirt.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/xboxvirt.svg"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
