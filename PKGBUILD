# Maintainer: Vadim Yanitskiy <fixeria@osmocom.org>
# Contributor: Kyle Keen <keenerd@gmail.com>
# Contributor: Dominik Heidler <dheidler@gmail.com>

pkgname=libuhd-firmware
pkgver=4.11.0.0
pkgrel=1
pkgdesc="Universal Software Radio Peripheral (USRP) userspace firmware"
arch=('any')
url="https://files.ettus.com/manual/"
license=('GPL-3.0-or-later')
depends=('libuhd')
source=("https://github.com/EttusResearch/uhd/releases/download/v$pkgver/uhd-images_$pkgver.tar.xz")
sha256sums=('7525e623dc8d5c8c0bbdd671697e1a49a993d174b2499496d0a5412f57f0b02c')

package() {
  cd "$srcdir/uhd-images_$pkgver"
  install -d "$pkgdir/usr/share/uhd/images/"
  cp -r * "$pkgdir/usr/share/uhd/images/"
}

