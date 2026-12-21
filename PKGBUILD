# Maintainer: pshycodr <https://github.com/pshycodr/airctl>
pkgname=airctl
pkgver=0.6.0
pkgrel=1
pkgdesc="Modern WiFi and DNS management tool for Linux"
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
  'python-build'
  'python-installer'
  'python-wheel'
  'python-setuptools'
)
checkdepends=('python')

source=("${pkgname}-${pkgver}.tar.gz::https://github.com/pshycodr/airctl/archive/refs/tags/v${pkgver}.tar.gz")
# CI stamps pkgver, pkgrel, and real checksum via updpkgsums at release time.
sha256sums=('d6f395142ed5854d3a3a1e217a8403f3ccc6b224633a466cee57158941b23cb5')

build() {
  cd "$srcdir/${pkgname}-${pkgver}"
  python -m build --wheel --no-isolation
}

check() {
  cd "$srcdir/${pkgname}-${pkgver}"
  python -m unittest discover -s tests -v
}

package() {
  cd "$srcdir/${pkgname}-${pkgver}"
  python -m installer --destdir="$pkgdir" dist/*.whl

  install -Dm644 assets/airctl.desktop \
    "$pkgdir/usr/share/applications/airctl.desktop"
  install -Dm644 assets/airctl.png \
    "$pkgdir/usr/share/icons/hicolor/256x256/apps/airctl.png"
  install -Dm644 LICENSE \
    "$pkgdir/usr/share/licenses/${pkgname}/LICENSE"
}
