# Maintainer: Elmar Athmer <elmar+aur at athmer dot org>
pkgname=plasma6-applets-deskhome
_pkgname=deskhome
_appid=io.github.deskhome
pkgver=1.10.0
pkgrel=1
pkgdesc='Home Assistant on the KDE Plasma 6 desktop: tiles with history graphs, light & switch control and a status overview'
arch=('any')
url='https://github.com/Charonscope/deskhome'
license=('GPL-3.0-only')
depends=(
  'dbus'
  'kcmutils'
  'kdeclarative'
  'kiconthemes'
  'kirigami'
  'kitemmodels'
  'knotifications'
  'ksvg'
  'kwallet'
  'libplasma'
  'plasma5support'
  'plasma-workspace'
  'qt6-declarative'
  'qt6-websockets'
)
checkdepends=('python')
optdepends=(
  'curl: pictures in notifications sent from Home Assistant'
  'wireplumber: volume sensor for Desk Status'
)
source=("$_pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('26fd6b1ac691f63b88a070aee1222433a9c4bdd2b7828057a6803801f7e65e68')

check() {
  cd "$_pkgname-$pkgver"
  DESKHOME_TEST_OUT="$srcdir/test-output" tests/run.sh
}

package() {
  cd "$_pkgname-$pkgver"
  local _dest="$pkgdir/usr/share/plasma/plasmoids/$_appid"
  install -Dm644 metadata.json -t "$_dest"
  cp -r --no-preserve=ownership,mode contents "$_dest/"
  install -Dm644 README.md -t "$pkgdir/usr/share/doc/$pkgname"
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname"
}
