# Maintainer: Matthew Phillips
#
# Written by lendle's release workflow from tools/pkg/aur/PKGBUILD.in in
# https://github.com/matthewp/lendle; changes made here are overwritten
# by the next release.
pkgname=lendle-bin
pkgver=0.1.5
pkgrel=1
pkgdesc='Borrow checker for C (prebuilt)'
arch=('x86_64' 'aarch64')
url='https://lendle.cgull.org'
license=('BSD-3-Clause')
# glibc brings the C library's headers (and linux-api-headers), which
# lendle needs to check real code
depends=('glibc')
makedepends=('patchelf')
provides=('lendle')
conflicts=('lendle')
options=('!strip' '!debug')
_rel="https://github.com/matthewp/lendle/releases/download/v$pkgver"
source_x86_64=("lendle-$pkgver-linux-amd64.tar.gz::$_rel/lendle-linux-amd64.tar.gz")
source_aarch64=("lendle-$pkgver-linux-arm64.tar.gz::$_rel/lendle-linux-arm64.tar.gz")
sha256sums_x86_64=('dc07830f39cd469df888510e537e38185dde38c1117a078d88a1cb11c557010d')
sha256sums_aarch64=('efbe35cb24d2a50f33f432adb87dd7dc68e66080720b0954301605b93ddee217')

package() {
  local d
  case $CARCH in
    x86_64) d=lendle-linux-amd64 ;;
    aarch64) d=lendle-linux-arm64 ;;
  esac
  # lendle finds Clang's headers next to the real path of its binary
  # (bin/../lib/clang/<major>), so bin/ and lib/ stay together
  install -d "$pkgdir/usr/lib/lendle" "$pkgdir/usr/bin"
  cp -r --no-preserve=ownership "$d/bin" "$d/lib" "$pkgdir/usr/lib/lendle/"
  # release archives up to 0.1.5 have a RUNPATH left from the build
  # machine; the binary needs no library search path
  patchelf --remove-rpath "$pkgdir/usr/lib/lendle/bin/lendle"
  ln -s /usr/lib/lendle/bin/lendle "$pkgdir/usr/bin/lendle"
  install -Dm644 "$d/include/lendle.h" "$pkgdir/usr/include/lendle.h"
  install -Dm644 "$d/share/man/man1/lendle.1" "$pkgdir/usr/share/man/man1/lendle.1"
  install -Dm644 "$d/README.md" "$pkgdir/usr/share/doc/lendle/README.md"
  install -Dm644 "$d/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
