# Maintainer: MeoArch <https://github.com/QwQdoge>
_srcdir=MeoSettings-0a6a1c22f3f041abf63a8f4b074a3728c7237f25
pkgname=meo-settings-beta
pkgver=0.3.1beta2
pkgrel=1
pkgdesc="Meo Settings application for MeoArch (Beta channel)"
arch=('x86_64')
conflicts=('meo-settings')
provides=('meo-settings=0.3.1beta2')
url='https://github.com/QwQdoge/MeoSettings'
license=('GPL-3.0-or-later')
depends=('meo-account' 'meo-icon-studio>=0.1.0' 'meoui-qml>=1.0.4beta1' 'meo-kde-runtime>=0.4.0beta3-7'
         'qt6-declarative' 'qt6-svg' 'qt6-multimedia' 'kservice' 'libkscreen>=6.8' 'kconfig' 'kcoreaddons' 'ki18n' 'solid')
makedepends=('cmake' 'ninja' 'qt6-tools' 'extra-cmake-modules')
source=('MeoSettings-0a6a1c22f3f041abf63a8f4b074a3728c7237f25.tar.gz::https://codeload.github.com/QwQdoge/MeoSettings/tar.gz/0a6a1c22f3f041abf63a8f4b074a3728c7237f25')
sha256sums=('edad2dcb9969d7134be8c20b0b338218a96d2e31e72e0ecd95786527dee06683')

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
