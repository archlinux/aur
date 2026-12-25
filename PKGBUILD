# Maintainer: Andreas Baumann <mail@andreasbaumann.cc>
# Conributor: Felix Yan <felixonmars@archlinux.org>
# Conributor: Antonio Rojas <arojas@archlinux.org>
# Contributor: Andrea Scarpino <andrea@archlinux.org>

pkgname=libkcompactdisc
pkgver=25.12.4
pkgrel=2
pkgdesc='A library for interfacing with CDs'
url='https://www.kde.org/'
arch=(x86_64)
license=(GPL-2.0-or-later LGPL-2.0-or-later)
depends=(alsa-lib
         libstdc++
         glibc
         ki18n
         phonon-qt6
         qt6-base
         solid)
makedepends=(extra-cmake-modules)
source=(https://download.kde.org/stable/release-service/$pkgver/src/$pkgname-$pkgver.tar.xz{,.sig})
sha256sums=('8b175b39f777db988a3b6ee00cefa9c4c90d067e1065b658fa6125d8ad5206d2'
            'SKIP')
validpgpkeys=(CA262C6C83DE4D2FB28A332A3A6A4DB839EAA6D7  # Albert Astals Cid <aacid@kde.org>
              F23275E4BF10AFC1DF6914A6DBD2CE893E2D1C87  # Christoph Feck <cfeck@kde.org>
              D81C0CB38EB725EF6691C385BB463350D6EF31EF  # Heiko Becker <heiko.becker@kde.org>
              BB3BBC09300B996BB6410F0DA46B764DA84B2EE8) # Marco Martin <notmart@gmail.com>, signed 25.12.4

build() {
  cmake -B build -S $pkgname-$pkgver \
    -DBUILD_TESTING=OFF
  cmake --build build
}

package() {
  DESTDIR="$pkgdir" cmake --install build
}
