# Maintainer: Chris Lane <aur at chrislane dot com>

_pkgname=calf
pkgname="$_pkgname-no-gui"
pkgver=0.90.9
pkgrel=1
pkgdesc='LV2 plug-in suite and standalone Jack host - GUI disabled'
arch=('x86_64')
url='https://calf-studio-gear.org'
_url="https://github.com/calf-studio-gear/calf"
license=(
  GPL-2.0-or-later
  LGPL-2.0-or-later
)
provides=('calf')
conflicts=('calf')
depends=('expat' 'fluidsynth' 'jack')
makedepends=('cmake' 'lv2')
source=("$_url/archive/refs/tags/$pkgver.tar.gz"
        "cmake-4.5-install-code.patch")
sha512sums=('dcde27f42f00f189c1ff8f276799cc3db2f0518f41461f9db1eca30cc8376fc475db3d3230413a45a30638b394e4d5f564468c8231d6bae77270161eb251698b'
            'b1315983a6b825ffe83ed56b8d678093ec9af3329260147069c7fac4065b3e4affaa7aa5dcafb5428fd381f80f31bedb320a31aab71f3e24fb1f961d31151db3')

prepare() {
  cd "$_pkgname-$pkgver"
  # https://github.com/calf-studio-gear/calf/pull/414 - fix build with CMake 4.5
  patch -Np1 -i ../cmake-4.5-install-code.patch
}

build() {
  local cmake_options=(
    -B build
    -DCMAKE_BUILD_TYPE=None
    -DCMAKE_INSTALL_PREFIX=/usr
    -DWANT_EXPERIMENTAL=ON
    -DWANT_GUI=OFF
    -DWANT_LASH=OFF
    -S "$_pkgname-$pkgver"
    -W no-dev
  )

  cmake "${cmake_options[@]}"
  cmake --build build
}

package() {
  DESTDIR="$pkgdir" cmake --install build

  install -Dm644 $_pkgname-$pkgver/{AUTHORS,ChangeLog,README.md} -t "$pkgdir/usr/share/doc/$pkgname"
}

# vim:set ts=2 sw=2 et:
