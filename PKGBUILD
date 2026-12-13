# Maintainer: Christoph Brill <aur@christophbrill.de>

pkgname=safe-c-bin
_pkgname=safe-c
pkgver=0.5.12
pkgrel=1
pkgdesc='C and C++ with compile-time memory safety checks (safecc, safec++), prebuilt binary'
arch=('x86_64')
url='https://safe-c-project.github.io'
license=('Apache-2.0 WITH LLVM-exception')
depends=('glibc' 'gcc-libs' 'zlib' 'zstd' 'linux-api-headers')
provides=("$_pkgname=$pkgver")
conflicts=("$_pkgname")
options=('!strip' '!debug' '!lto' 'staticlibs')
source=("$pkgname-$pkgver-$CARCH.tar.gz::https://github.com/safe-c-project/safe-c/releases/download/$_pkgname-v$pkgver/safe-c-linux-$CARCH.tar.gz"
        "LICENSE-$pkgver.TXT::https://raw.githubusercontent.com/safe-c-project/safe-c/$_pkgname-v$pkgver/LICENSE.TXT")
sha256sums=('46ff1387907e6d4f29aff8b4b31fcb9bd2113736d50258d4be23ea14a779eb6e'
            '8d85c1057d742e597985c7d4e6320b015a9139385cff4cbae06ffc0ebe89afee')

package() {
  # The release is relocatable: the wrappers and clang locate their headers
  # and runtimes relative to themselves (following symlinks), so keep the
  # tree intact under /opt and only link the entry points onto PATH.
  install -d "$pkgdir/opt"
  cp -a --no-preserve=ownership "$srcdir/safe-c-linux-$CARCH" "$pkgdir/opt/$_pkgname"

  install -d "$pkgdir/usr/bin"
  ln -s /opt/$_pkgname/bin/safecc "$pkgdir/usr/bin/safecc"
  ln -s /opt/$_pkgname/bin/safec++ "$pkgdir/usr/bin/safec++"

  install -Dm644 "$srcdir/LICENSE-$pkgver.TXT" "$pkgdir/usr/share/licenses/$pkgname/LICENSE.TXT"
  install -d "$pkgdir/usr/share/doc/$_pkgname"
  ln -s /opt/$_pkgname/README.md "$pkgdir/usr/share/doc/$_pkgname/README.md"
}
