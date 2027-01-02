# Maintainer: MeoArch <https://github.com/QwQdoge>
_srcdir=MeoSettings-fe066f27eab1d30c9723c10e77c5b5e7c42d7d58
pkgname=meo-settings-beta
pkgver=0.3.1beta7
pkgrel=1
pkgdesc="Meo Settings application for MeoArch (Beta channel)"
arch=('x86_64')
conflicts=('meo-settings')
provides=('meo-settings=0.3.1beta7')
url='https://github.com/QwQdoge/MeoSettings'
license=('GPL-3.0-or-later')
depends=('meo-account' 'meo-icon-studio>=0.1.0' 'meoui-qml>=1.0.4beta1' 'meo-kde-runtime>=0.4.0beta3-7'
         'qt6-declarative' 'qt6-svg' 'qt6-multimedia' 'kservice' 'libkscreen>=6.8' 'kconfig' 'kcoreaddons' 'ki18n' 'solid')
optdepends=('meo-config-schemas: declarative graphical config schemas for Pacman, GRUB, AUR helpers, GameMode, and OmniStore')
makedepends=('cmake' 'ninja' 'qt6-tools' 'extra-cmake-modules')
source=('MeoSettings-fe066f27eab1d30c9723c10e77c5b5e7c42d7d58.tar.gz::https://codeload.github.com/QwQdoge/MeoSettings/tar.gz/fe066f27eab1d30c9723c10e77c5b5e7c42d7d58')
sha256sums=('4b964b6781b4c34367539ac45245de13e0377ed2eceaa34353a26668744a8632')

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
