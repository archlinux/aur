# Maintainer: nezu (aka dumbasPL) <vapciogaming@gmail.com>
pkgname=qmodmaster
pkgver=0.5.3_beta
pkgrel=1
_ver=${pkgver//_/-}
pkgdesc='QModMaster is a free Qt-based implementation of a ModBus master application. A graphical user interface allows easy communication with ModBus RTU and TCP slaves. QModMaster also includes a bus monitor for examining all traffic on the bus.'
arch=('x86_64' 'aarch64')
url='https://github.com/elbarbas/QModMaster'

license=('GPL-3.0-or-later')
depends=('qt6-base')
makedepends=('qt6-tools' 'qt6-5compat')

source=("$pkgname-$pkgver.tar.gz::https://github.com/elbarbas/QModMaster/archive/refs/tags/v$_ver.tar.gz"
        "$pkgname.desktop"
        "hideini.patch"
        "busmonitor-decls.patch")
sha256sums=('daeab3ace3afbdc8e6a2259cef117723727d2ec73fa3e061ed846900d7ea636a'
            '26d18d302fd86ff608ee55c75190c8f1622adc688f324564da25bf28f6742c6e'
            '7e5475b08ca06dd6ecc6ad223a1c96897c7e2d9ff4671fd8e4ff640dafc2dcca'
            '335a6b238508d92b7aa3685a360c7ce7e97adc40b5b3e4106b5d612b1e1d1fba')

prepare() {
  cd "$srcdir/QModMaster-$_ver"
  patch --strip=1 --input="${srcdir}/hideini.patch"
  patch --strip=1 --input="${srcdir}/busmonitor-decls.patch"
}

build() {
  cd "$srcdir/QModMaster-$_ver"
  qmake6 CONFIG+=c++17
  make
}

package() {
  mkdir -p "$pkgdir/usr/share/$pkgname/data/"
  mkdir -p "$pkgdir/usr/share/applications"
  mkdir -p "$pkgdir/usr/bin"

  cp "$srcdir/QModMaster-$_ver/qModMaster" "$pkgdir/usr/bin/$pkgname"
  cp "$srcdir/QModMaster-$_ver/icons/connect-24.png" "$pkgdir/usr/share/$pkgname/data/icon.png"
  cp "$srcdir/$pkgname.desktop" "$pkgdir/usr/share/applications/"
}

