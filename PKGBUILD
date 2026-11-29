# Maintainer: Jose Riha <jose1711 gmail com>

pkgname=holyiot-beacon-config-git
_pkgname=holyiot-beacon-config
pkgver=r4.9b8ad4f
pkgrel=1
pkgdesc="Configure Holyiot BLE beacons (UUID, major/minor, name, TX power, interval) from Linux without the vendor app"
arch=('any')
url="https://github.com/michaelsidenius/holyiot-beacon-config"
license=('MIT')
depends=('python' 'python-bleak' 'bluez')
makedepends=('git')
optdepends=('bluez-utils: btmon for status --hci-timing'
            'sudo: status --hci-timing')
provides=("${_pkgname}")
conflicts=("${_pkgname}")
source=("git+${url}.git")
sha256sums=('SKIP')

pkgver() {
  cd "${_pkgname}"
  printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

package() {
  cd "${_pkgname}"
  install -Dm755 holyiot_config.py "${pkgdir}/usr/bin/holyiot-config"
  ln -s holyiot-config "${pkgdir}/usr/bin/holyiot_config.py"
  install -Dm644 README.md PROTOCOL.md passwords.example.txt -t "${pkgdir}/usr/share/doc/${_pkgname}/"
  install -Dm644 LICENSE -t "${pkgdir}/usr/share/licenses/${pkgname}/"
}
