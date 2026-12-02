# Maintainer: hawkeye116477 <hawkeye116477 at gmail dot com>
pkgname=areyoulowbattery
pkgver=0.7.0
pkgrel=1
pkgdesc="Battery monitor & system tray for wireless gaming peripherals"
arch=('x86_64')
url="https://github.com/ryan-mant/AreYouLowBattery"
license=('MIT')
makedepends=("python-build" "python-installer" "python-wheel" 
"python-setuptools" "git")
depends=("python" "python-yaml" "pyside6" "python-hidapi" "python-certifi" "python-dbus" "hicolor-icon-theme")
install=areyoulowbattery.install
source=("${pkgname}::git+https://github.com/ryan-mant/AreYouLowBattery.git#tag=v${pkgver}"
        "pyproject.patch")
sha256sums=('SKIP'
            '3a56d6797306c58af254bff6db33e28e8774f935f88908c7c419b50cdbe22bcc')

build() {
  cd "$pkgname"
  patch -Np1 -i ../pyproject.patch
  mv "./cli.py" "./$pkgname"/
  python -m build --wheel --no-isolation
}

package() {
  cd "$pkgname"
	python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 "rules/99-areyoulowbattery.rules" \
    "${pkgdir}/usr/lib/udev/rules.d/99-areyoulowbattery.rules"
  install -d "${pkgdir}/usr/share/icons/hicolor/256x256/apps"
  install -Dm644 "assets/icon.png" \
    "${pkgdir}/usr/share/icons/hicolor/256x256/apps/areyoulowbattery.png"
  install -Dm644 "packaging/linux/areyoulowbattery.service" "${pkgdir}/usr/lib/systemd/user/areyoulowbattery.service"
  install -Dm644 "packaging/linux/areyoulowbattery.desktop" "${pkgdir}/usr/share/applications/areyoulowbattery.desktop"
  install -Dm644 LICENSE -t "${pkgdir}/usr/share/licenses/${pkgname}/"
}
