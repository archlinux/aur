# Maintainer: tak0dan <200241398+tak0dan@users.noreply.github.com>
# Contributor: Rustmilian Rustmilian@proton.me
pkgname=calamares-sunshine
_pkgname=calamares
pkgver=3.4.2
pkgrel=14
pkgdesc="Calamares installer with the Sunshine OS patches (pages scroll to fit the screen, EFI/swap disk picture, readable partition legend) and modules"
url="https://github.com/tak0dan/calamares-sunshine"
license=('GPL-3.0-or-later')
arch=('x86_64')
provides=("calamares=$pkgver")
conflicts=('calamares')
depends=('kcoreaddons' 'kpmcore' 'libpwquality' 'qt6-declarative' 'qt6-svg' 'yaml-cpp')
makedepends=('git' 'extra-cmake-modules' 'libglvnd' 'ninja' 'qt6-tools' 'qt6-translations')
source=("$_pkgname-$pkgver.tar.gz::https://codeberg.org/Calamares/calamares/releases/download/v$pkgver/calamares-$pkgver.tar.gz"
        "sunshine::git+$url.git#tag=v$pkgver-$pkgrel"
        "sunshine-upgrade::git+https://github.com/tak0dan/sunshine-upgrade.git#tag=v1.1.0")
sha256sums=('733bbbb00dc9f84874bd5c22960952f317ea2537565431179fa2152b2fbfdccc' 'SKIP' 'SKIP')

prepare() {
  cd "$srcdir/$_pkgname-$pkgver"
  for p in "$srcdir"/sunshine/patches/*.patch; do patch -Np1 -i "$p"; done
  cp -r "$srcdir/sunshine-upgrade/calamares/sunshineupgrade" src/modules/
  cp -r "$srcdir"/sunshine/modules/* src/modules/
}

build() {
  local _skip_modules=(dracut dracutlukscfg dummycpp dummyprocess dummypython dummypythonqt initramfs initramfscfg
                       interactiveterminal packagechooser packagechooserq services-openrc)
  cmake -B build -S "$srcdir/$_pkgname-$pkgver" -G Ninja \
    -DCMAKE_BUILD_TYPE=Release -DCMAKE_INSTALL_PREFIX=/usr -DCMAKE_INSTALL_LIBDIR=lib \
    -DWITH_QT6=ON -DINSTALL_CONFIG=ON -DSKIP_MODULES="${_skip_modules[*]}" -DBUILD_TESTING=OFF \
    -DKDE_INSTALL_BINDIR=/usr/bin -DKDE_INSTALL_SBINDIR=/usr/sbin -DKDE_INSTALL_LIBDIR=/usr/lib \
    -DKDE_INSTALL_LIBEXECDIR=/usr/libexec -DKDE_INSTALL_INCLUDEDIR=/usr/include -DKDE_INSTALL_LOCALSTATEDIR=/var \
    -DKDE_INSTALL_SHAREDSTATEDIR=/usr/share -DKDE_INSTALL_DATAROOTDIR=/usr/share -DKDE_INSTALL_DATADIR=/usr/share \
    -DKDE_INSTALL_LOCALEDIR=/usr/share/locale -DKDE_INSTALL_MANDIR=/usr/share/man -DKDE_INSTALL_INFODIR=/usr/share/info \
    -DKDE_INSTALL_SYSCONFDIR=/etc -Wno-dev
  cmake --build build
}

package() {
  DESTDIR="$pkgdir" cmake --install build
}
