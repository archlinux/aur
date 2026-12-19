# Maintainer: Christoph Brill <aur@christophbrill.de>

pkgname=safe-c-bin
_pkgname=safe-c
pkgver=0.5.25
pkgrel=1
pkgdesc='C and C++ with compile-time memory safety checks (safecc, safec++), prebuilt binary'
arch=('x86_64' 'aarch64')
url='https://safe-c-project.github.io'
license=('Apache-2.0 WITH LLVM-exception')
depends=('glibc' 'gcc-libs' 'zlib' 'zstd' 'linux-api-headers')
provides=("$_pkgname=$pkgver")
conflicts=("$_pkgname")
options=('!strip' '!debug' '!lto' 'staticlibs')
_url="https://github.com/safe-c-project/safe-c/releases/download/$_pkgname-v$pkgver"
source=("LICENSE-$pkgver.TXT::https://raw.githubusercontent.com/safe-c-project/safe-c/$_pkgname-v$pkgver/LICENSE.TXT")
source_x86_64=("$pkgname-$pkgver-x86_64.tar.gz::$_url/safe-c-linux-x86_64.tar.gz")
source_aarch64=("$pkgname-$pkgver-aarch64.tar.gz::$_url/safe-c-linux-arm64.tar.gz")
sha256sums=('8d85c1057d742e597985c7d4e6320b015a9139385cff4cbae06ffc0ebe89afee')
sha256sums_x86_64=('902d6ab879e05eb13f149ac84e5c226a95b63653e124588a20df1375ba88bf1f')
sha256sums_aarch64=('e096f7c3af8b9bbf31ce0b2fe6a1e4d15cee61c714b045a33d5ab456a411bb6f')

package() {
  # The release is relocatable: the wrappers and clang locate their headers
  # and runtimes relative to themselves (following symlinks), so keep the
  # tree intact under /opt and only link the entry points onto PATH.
  local _dir
  case $CARCH in
    x86_64) _dir=safe-c-linux-x86_64 ;;
    aarch64) _dir=safe-c-linux-arm64 ;;
  esac

  install -d "$pkgdir/opt"
  cp -a --no-preserve=ownership "$srcdir/$_dir" "$pkgdir/opt/$_pkgname"

  install -d "$pkgdir/usr/bin"
  ln -s /opt/$_pkgname/bin/safecc "$pkgdir/usr/bin/safecc"
  ln -s /opt/$_pkgname/bin/safec++ "$pkgdir/usr/bin/safec++"

  install -Dm644 "$srcdir/LICENSE-$pkgver.TXT" "$pkgdir/usr/share/licenses/$pkgname/LICENSE.TXT"
  install -d "$pkgdir/usr/share/doc/$_pkgname"
  ln -s /opt/$_pkgname/README.md "$pkgdir/usr/share/doc/$_pkgname/README.md"
}
