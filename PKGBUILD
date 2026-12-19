# Maintainer: MeoArch <https://github.com/QwQdoge>
_srcdir=MeoSettings-10e5ae5e171e7076a493e75b3d528961aa7a96e9
pkgname=meo-settings-beta
pkgver=0.3.1beta5
pkgrel=1
pkgdesc="Meo Settings application for MeoArch (Beta channel)"
arch=('x86_64')
conflicts=('meo-settings')
provides=('meo-settings=0.3.1beta5')
url='https://github.com/QwQdoge/MeoSettings'
license=('GPL-3.0-or-later')
depends=('meo-account' 'meo-icon-studio>=0.1.0' 'meoui-qml>=1.0.4beta1' 'meo-kde-runtime>=0.4.0beta3-7'
         'qt6-declarative' 'qt6-svg' 'qt6-multimedia' 'kservice' 'libkscreen>=6.8' 'kconfig' 'kcoreaddons' 'ki18n' 'solid')
optdepends=('meo-config-schemas: declarative graphical config schemas for Pacman, GRUB, AUR helpers, GameMode, and OmniStore')
makedepends=('cmake' 'ninja' 'qt6-tools' 'extra-cmake-modules')
source=('MeoSettings-10e5ae5e171e7076a493e75b3d528961aa7a96e9.tar.gz::https://codeload.github.com/QwQdoge/MeoSettings/tar.gz/10e5ae5e171e7076a493e75b3d528961aa7a96e9')
sha256sums=('3dc523e439adff5def3841b80e890201b3f8b70f8d9605e4d84f2653d10dd5b2')

build() {
  cmake -S "$srcdir/$_srcdir" -B build -G Ninja -DCMAKE_BUILD_TYPE=Release -DCMAKE_INSTALL_PREFIX=/usr \
    -DCMAKE_INSTALL_LIBDIR=lib -DCMAKE_INSTALL_LIBEXECDIR=lib -DBUILD_TESTING=OFF
  cmake --build build --parallel "${MEO_BUILD_PARALLEL_LEVEL:-1}"
}

package() {
  DESTDIR="$pkgdir" cmake --install build
  install -Dm644 "$srcdir/$_srcdir/LICENSE" \
    "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
