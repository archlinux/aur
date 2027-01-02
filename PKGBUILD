# Maintainer: MeoArch <https://github.com/QwQdoge>
_srcdir=meo-login-manager-ed5a9a8c21e1137817e1f518e8160b5e83974c0b
pkgname=meo-plasma-login-manager-beta
pkgver=6.8.1
pkgrel=5
pkgdesc="Meo Login display manager for MeoArch (Beta channel)"
arch=('x86_64')
url='https://github.com/QwQdoge/meo-login-manager'
license=('GPL-2.0-or-later')
depends=('glibc' 'kauth' 'kcmutils' 'kconfig' 'kcoreaddons' 'kdbusaddons'
         'ki18n' 'kio' 'kirigami' 'kpackage' 'kservice' 'kwindowsystem'
         'layer-shell-qt' 'libkscreen' 'libplasma>=6.8' 'libstdc++' 'libxau' 'pam'
         'plasma-workspace>=6.8' 'qt6-5compat' 'qt6-base' 'qt6-declarative' 'sh'
         'systemd-libs')
makedepends=('cmake' 'ninja' 'extra-cmake-modules' 'qt6-tools')
options=('!debug')
provides=('plasma-login-manager=6.8.1' 'meo-plasma-login-manager=6.8.1')
conflicts=('plasma-login-manager' 'meo-plasma-login-manager')
replaces=('plasma-login-manager')
source=('meo-login-manager-ed5a9a8c21e1137817e1f518e8160b5e83974c0b.tar.gz::https://codeload.github.com/QwQdoge/meo-login-manager/tar.gz/ed5a9a8c21e1137817e1f518e8160b5e83974c0b'
        'meo-session.conf')
sha256sums=('52f456eee62d0acbb34a2bcf496bd0635dfc0a44898c5a58d3b48af899bbbb10'
            '1a79c04e5b351b827bd1b0319c939de1513864955c43d7fd865369355fd80d13')

# $srcdir/$_srcdir. The public product is Meo Login, while PAM, systemd,
# configuration and service identifiers intentionally stay compatible with
# upstream Plasma Login Manager.
build() {
  cmake -S "$srcdir/$_srcdir" -B build -G Ninja \
    -DCMAKE_BUILD_TYPE=Release \
    -DCMAKE_INSTALL_PREFIX=/usr \
    -DINSTALL_PAM_CONFIGURATION=ON
  cmake --build build --parallel "${MEO_BUILD_PARALLEL_LEVEL:-1}"
}

package() {
  DESTDIR="$pkgdir" cmake --install build
  install -Dm644 "$srcdir/$_srcdir/LICENSE" \
    "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  # Preselect Meo without autologin. The greeter still exposes every installed
  # Wayland session, including ordinary KDE Plasma, so users can switch freely.
  install -Dm644 "$srcdir/meo-session.conf" \
    "$pkgdir/etc/plasmalogin.conf.d/20-meo-session.conf"
}
