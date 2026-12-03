# Maintainer: Bertrand <bertrand@bmi.ovh>
# Contributor: Tasos Sahanidis <aur@tasossah.com> (upstream AUR package ckb-next-git)
# Contributor: makz <contact+aur@makz.me>
# Contributor: Light2Yellow <oleksii.vilchanskyi@gmail.com>
#
# Fork de ckb-next avec le support du Corsair K55 Core (PR 1336 en amont).

pkgname=ckb-n-git
pkgver=0.6.2.r168.g34df24b5
pkgrel=1
epoch=1
pkgdesc="Corsair Keyboard and Mouse Input Driver with K55 Core support (ckb-next fork), git master branch"
arch=('i686' 'pentium4' 'x86_64')
url="https://github.com/berturion/ckb-next"
license=('GPL2')
depends=('qt6-base' 'hicolor-icon-theme' 'quazip-qt6' 'qt6-tools' 'qt6-wayland' 'libxcb' 'xcb-util-wm' 'python3' 'python-pyqt6' 'wayland-protocols')
makedepends=('git' 'cmake')
optdepends=('libpulse')
conflicts=('ckb-git' 'ckb-git-latest' 'ckb-next' 'ckb-next-git')
provides=('ckb-next')
install=ckb-n-git.install
source=("$pkgname::git+https://github.com/berturion/ckb-next.git"
        'AUR-wrapper::git+https://github.com/ckb-next/AUR-wrapper.git')
sha256sums=('SKIP' 'SKIP')

pkgver() {
  cd "$srcdir/$pkgname"
  # based only on tags, always has long version as it's a rolling release
  # discards v, replaces dashes with dots
  git describe --tags --long | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

build() {
  cd "$srcdir/$pkgname"

  cmake -H. -Bbuild                               \
    -DCMAKE_INSTALL_PREFIX="/usr"                 \
    -DCMAKE_BUILD_TYPE="Release"                  \
    -DCMAKE_INSTALL_LIBDIR="lib"                  \
    -DCMAKE_INSTALL_LIBEXECDIR="lib"              \
    -DDISABLE_UPDATER=1                           \
    -DUDEV_RULE_DIRECTORY="/usr/lib/udev/rules.d" \
    -DFORCE_INIT_SYSTEM="systemd"
  cmake --build build --target all
}

package() {
  cd "$srcdir/$pkgname"

  DESTDIR="$pkgdir" cmake --build build --target install

  # Rename the real binary and add the wrapper
  mv "$pkgdir/usr/bin/ckb-next" "$pkgdir/usr/bin/ckb-next.real"

  cd "$srcdir/AUR-wrapper"
  install -Dm755 AUR_wrapper.py "$pkgdir/usr/bin/ckb-next"
}
