# Maintainer: HurricanePootis <hurricanepootis@protonmail.com>
# Contributor: Julien Savard <juju@juju2143.ca>
# Contributor: John Cesarz <commandz@commandblockguy.xyz>
# Contributor: Nathaniel van Diepen <eeems@eeems.codes>

pkgname=ticemu
pkgver=3.0.3
url='https://ce-programming.github.io/CEmu/'
pkgrel=1
makedepends=('git' 'cmake' 'ninja')
depends=('qt6-base' 'libarchive' 'libusb' 'libgcc' 'libstdc++' 'glibc' 'lua54' 'hicolor-icon-theme' 'capstone')
pkgdesc='Third-party TI-84 Plus CE / TI-83 Premium CE emulator, focused on developer features'
license=('GPL-3.0-or-later')
arch=('x86_64')
source=("$pkgname::git+https://github.com/CE-Programming/CEmu.git#tag=v${pkgver}"
	"git+https://github.com/CE-Programming/zdis.git")
sha256sums=('ec81d1e7ec51b67415e96f217917efc3ba1aecb41913ca20b3edcf6c8024789c'
            'SKIP')
prepare(){
  cd "$srcdir/$pkgname"
  git submodule init
  git config submodule.core/debug/zdis.url "$srcdir/zdis"
  git -c protocol.file.allow=always submodule update
}

build() {
  cd "$srcdir"
  cmake -B build -S "$srcdir/$pkgname/gui/qt" \
  -GNinja \
  -DCMAKE_INSTALL_PREFIX=/usr \
  -DCMAKE_BUILD_TYPE=None \
  -DCMAKE_C_FLAGS="$CFLAGS -DNDEBUG" \
  -DCMAKE_CXX_FLAGS="$CXXFLAGS -DNDEBUG" \
  -DCMAKE_SKIP_RPATH=ON \
  -DCMAKE_SKIP_INSTALL_RPATH=ON \
  -DSHORT_VERSION="v${pkgver}" \
  -DIS_OFFICIAL_RELEASE_VERSION=ON \
  -DCEMU_DEPENDENCY_PROVIDER=system \
  -DCEMU_SOL2_PROVIDER=cpm

  cmake --build build

}
package() {
  install -Dm644 "$srcdir/$pkgname/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 "$srcdir/build/cemu.desktop" "$pkgdir/usr/share/applications/CEmu.desktop"
  for _size in {16,20,22,24,32,36,48,64,72,96,128,192,256,512}
  do
	install -Dm644 "$srcdir/$pkgname/gui/qt/resources/icons/linux/cemu-${_size}x${_size}.png" "$pkgdir/usr/share/icons/hicolor/${_size}x${_size}/apps/CEmu.png"
 done
  install -Dm644 "$srcdir/$pkgname/gui/qt/resources/linux/cemu.xml" "$pkgdir/usr/share/mime/packages/cemu.xml"
  install -Dm755 "$srcdir/build/CEmu" "$pkgdir/usr/bin/CEmu"

  sed -i 's/Icon=cemu/Icon=CEmu/g' "$pkgdir/usr/share/applications/CEmu.desktop"
}
