# Maintainer: Demir Yerli <demiryerli@gmail.com>

pkgname=gearshift-git
_pkgname=gearshift
pkgver=0.9.0.r0.gf82e15e
pkgrel=1
pkgdesc="Logitech G device control for Linux: DPI, lighting, buttons, macros, per-app profiles"
arch=('any')
url='https://github.com/dmahringer/Gearshift'
license=('GPL-3.0-or-later')
depends=('python' 'pyside6' 'python-jeepney')
makedepends=('git' 'python-build' 'python-installer' 'python-setuptools' 'python-wheel')
checkdepends=('python-pytest')
optdepends=('pipewire: software equalizer for headsets without a hardware EQ')
provides=("$_pkgname")
conflicts=("$_pkgname")
install=gearshift.install
source=("$_pkgname::git+$url.git")
sha256sums=('SKIP')

pkgver() {
  cd "$_pkgname"
  git describe --long --tags --abbrev=7 | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

build() {
  cd "$_pkgname"
  python -m build --wheel --no-isolation
}

check() {
  cd "$_pkgname"
  QT_QPA_PLATFORM=offscreen python -m pytest -q tests
}

package() {
  cd "$_pkgname"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 data/70-gearshift.rules     "$pkgdir/usr/lib/udev/rules.d/70-gearshift.rules"
  install -Dm644 data/gearshift-modules.conf "$pkgdir/usr/lib/modules-load.d/gearshift.conf"
  install -Dm644 data/gearshiftd.service     "$pkgdir/usr/lib/systemd/user/gearshiftd.service"
  install -Dm644 data/gearshift.desktop      "$pkgdir/usr/share/applications/gearshift.desktop"
  install -Dm644 gearshift/gui/gearshift.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/gearshift.svg"
}
