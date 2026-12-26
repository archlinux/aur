# Maintainer: Mark Wagie <mark dot wagie at proton dot me>
pkgname=android-tv-remote
_app_id="io.github.erenseymen.$pkgname"
pkgver=1.4.0
pkgrel=1
pkgdesc="A GTK-based remote control for Android TV devices"
arch=('any')
url="https://github.com/erenseymen/android-tv-remote"
license=('GPL-3.0-or-later')
depends=(
  'gtk4'
  'libadwaita'
  'python-adb-shell'
  'python-gobject'
  'python-psutil'
  'python-pyasn1'
  'python-rsa'
  'scrcpy'
)
makedepends=(
  'python-build'
  'python-installer'
  'python-setuptools'
  'python-wheel'
)
checkdepends=(
  'appstream'
  'desktop-file-utils'
)
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('99abebbbf9080cb3f9c02a2384bc14fb17a43bda8fdf36585bfbf69907393672')

build() {
  cd "$pkgname-$pkgver"
  python -m build --wheel --no-isolation
}

check() {
  cd "$pkgname-$pkgver"
  appstreamcli validate --no-net "data/${_app_id}.metainfo.xml"
  desktop-file-validate "data/${_app_id}.desktop"
}

package() {
  cd "$pkgname-$pkgver"
  python -m installer --destdir="$pkgdir" dist/*.whl

  # Remove compiled schemas
  rm -v "$pkgdir/usr/share/glib-2.0/schemas/gschemas.compiled"
}
