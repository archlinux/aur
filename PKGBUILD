# Maintainer: Antonio Rojas <arojas@archlinux.org>

pkgname=mauikit-calendar
pkgver=4.0.2
pkgrel=4
pkgdesc='Calendar support components for Maui applications'
url='https://mauikit.org/'
arch=(x86_64)
license=(LGPL-3.0-only)
depends=(akonadi
         akonadi-calendar
         glibc
         kcalendarcore
         kcalutils # KPim6CalendarUtils, no longer pulled in via akonadi-calendar
         kconfig
         kcontacts
         kcoreaddons
         ki18n
         kirigami
         kitemmodels
         libgcc
         libstdc++
         mauikit
         qt6-5compat # GraphicalEffects
         qt6-base
         qt6-declarative)
makedepends=(extra-cmake-modules)
source=(https://download.kde.org/stable/maui/$pkgname/$pkgver/$pkgname-$pkgver.tar.xz{,.sig})
sha256sums=('5a4455b8a8bd68df8faf174c21f0063f71dd69117af4f0c6e3f7eb8481f1a2ab'
            'SKIP')
validpgpkeys=(023625C8D02C0D8C15C3BABB86C793550794FEB8) # Camilo Higuita <milo.h@aol.com>                                    

build() {
  cmake -B build -S $pkgname-$pkgver
  cmake --build build
}

package() {
  DESTDIR="$pkgdir" cmake --install build
}
