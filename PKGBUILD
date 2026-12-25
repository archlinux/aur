# Maintainer: Antonio Rojas <arojas@archlinux.org>

pkgname=kjots
pkgver=6.0.0
pkgrel=4
pkgdesc='A note taking application using Akonadi'
url='https://www.kde.org/applications/utilities/kjots/'
arch=(x86_64)
license=(GPL-2.0-or-later
         LGPL-2.0-or-later)
depends=(akonadi
         akonadi-notes
         libgcc libstdc++
         glibc
         kbookmarks
         kcmutils
         kconfig
         kconfigwidgets
         kcoreaddons
         ki18n
         kio
         kitemmodels
         kmime
         kontactinterface
         kparts
         kpimtextedit
         kwidgetsaddons
         ktextaddons
         ktexttemplate
         kxmlgui
         libakonadi
         qt6-base)
makedepends=(extra-cmake-modules
             kdoctools
             ktextwidgets)
source=(https://download.kde.org/stable/$pkgname/$pkgver/$pkgname-$pkgver.tar.xz
        kjots-6.0.0-kmime-messageptr-api.patch
        kjots-6.0.0-kf6mime-rename.patch
        kjots-6.0.0-setcontexttext-klocalizedstring.patch)
sha256sums=('3909cc6df5ebeeabe7c9086fc95b54dcd2a1cf5ee1683e0ad6ea799105b4eb08'
            'd84b970505491b06a40482ba2182174c889d4c7bcb57055d1c80d97d02bfc88f'
            '4745fe4ad671f74d386983e10233cac4c1f8ea91e091243b437e3714e8370cc3'
            '9a1195130ed11b11d8f477a914d4d0b0528b19f31ee8016ba435a284b56ad5c7')
validpgpkeys=(D81C0CB38EB725EF6691C385BB463350D6EF31EF) # Heiko Becker <heiko.becker@kde.org>

prepare() {
  cd $pkgname-$pkgver
  patch -Np1 -i "$srcdir"/kjots-6.0.0-kmime-messageptr-api.patch
  # kmime moved into KDE Frameworks: its CMake package/target is now KF6Mime/KF6::Mime
  patch -Np1 -i "$srcdir"/kjots-6.0.0-kf6mime-rename.patch
  # Akonadi's setContextText() now takes KLocalizedString: 7 calls still used i18n()/i18nc()
  patch -Np1 -i "$srcdir"/kjots-6.0.0-setcontexttext-klocalizedstring.patch
}

build() {
  cmake -B build -S $pkgname-$pkgver \
    -DBUILD_TESTING=OFF
  cmake --build build
}

package() {
  DESTDIR="$pkgdir" cmake --install build
}
