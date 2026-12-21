# Maintainer: pshycodr <https://github.com/pshycodr/airctl>
pkgname=airctl-git
pkgver=0.6.0.r0.g2a64ebc
pkgrel=1
pkgdesc="Modern WiFi and DNS management tool for Linux (development version)"
arch=('any')
url="https://github.com/pshycodr/airctl"
license=('GPL-3.0-only')

depends=(
  'python'
  'python-gobject'
  'gtk4'
  'gtk4-layer-shell'
  'networkmanager'
  'python-dbus-next'
  'python-rich'
  'speedtest-cli'
  'adwaita-icon-theme'
  'librsvg'
)
optdepends=(
  'polkit: elevated systemd-resolved DNS setup'
  'xdg-utils: open GitHub links'
)
makedepends=(
  'git'
  'python-build'
  'python-installer'
  'python-wheel'
  'python-setuptools'
)
checkdepends=('python')

provides=('airctl')
conflicts=('airctl')

source=("git+https://github.com/pshycodr/airctl.git")
sha256sums=('SKIP')

pkgver() {
  cd "$srcdir/airctl"
  git describe --long --tags --abbrev=7 | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

build() {
  cd "$srcdir/airctl"
  python -m build --wheel --no-isolation
}

check() {
  cd "$srcdir/airctl"
  python -m unittest discover -s tests -v
}

package() {
  cd "$srcdir/airctl"
  python -m installer --destdir="$pkgdir" dist/*.whl

  install -Dm644 assets/airctl.desktop \
    "$pkgdir/usr/share/applications/airctl.desktop"
  install -Dm644 assets/airctl.png \
    "$pkgdir/usr/share/icons/hicolor/256x256/apps/airctl.png"
  install -Dm644 LICENSE \
    "$pkgdir/usr/share/licenses/${pkgname}/LICENSE"
}
