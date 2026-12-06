# Maintainer: Umar Alfarouk <medrivia@gmail.com>

_pkgname=cargo-mutants
pkgname=cargo-mutants-bin
pkgver=27.1.0
pkgrel=1
pkgdesc="Inject bugs and see if your tests catch them"
arch=('x86_64')
url="https://github.com/sourcefrog/cargo-mutants"
license=('MIT')
depends=('cargo' 'libgcc')
provides=("cargo-mutants=$pkgver")
conflicts=('cargo-mutants')
source=("$_pkgname-$pkgver.tar.gz::https://github.com/sourcefrog/$_pkgname/releases/download/v$pkgver/$_pkgname-x86_64-unknown-linux-gnu.tar.gz"
        "LICENSE-$pkgver::https://raw.githubusercontent.com/sourcefrog/$_pkgname/v$pkgver/LICENSE")
sha256sums=('dfe6dc37d0342c891d2829b5a695aa57c2d0edecef7e7d0399a30cc6e206411e'
            '479cbeb2506157776cf80abe31df18065d0fe50b5816ff77bfd75d5deb04ab5c')
options=('!debug')

package() {
  cd "$srcdir"

  install -Dm755 "$_pkgname" "$pkgdir/usr/bin/$_pkgname"
  install -Dm644 "LICENSE-$pkgver" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
