# Maintainer: Umar Alfarouk <medrivia@gmail.com>

_pkgname=cargo-hakari
pkgname=cargo-hakari-bin
pkgver=0.9.39
pkgrel=1
pkgdesc="Manage workspace-hack packages to speed up builds in large workspaces"
arch=('x86_64' 'aarch64')
url="https://github.com/guppy-rs/guppy"
license=('MIT OR Apache-2.0')
provides=("cargo-hakari=$pkgver")
conflicts=('cargo-hakari')
source_x86_64=("$_pkgname-$pkgver-x86_64.tar.gz::https://github.com/guppy-rs/guppy/releases/download/$_pkgname-$pkgver/$_pkgname-$pkgver-x86_64-unknown-linux-gnu.tar.gz"
               "LICENSE-MIT-$pkgver::https://raw.githubusercontent.com/guppy-rs/guppy/$_pkgname-$pkgver/LICENSE-MIT"
               "LICENSE-APACHE-$pkgver::https://raw.githubusercontent.com/guppy-rs/guppy/$_pkgname-$pkgver/LICENSE-APACHE")
source_aarch64=("$_pkgname-$pkgver-aarch64.tar.gz::https://github.com/guppy-rs/guppy/releases/download/$_pkgname-$pkgver/$_pkgname-$pkgver-aarch64-unknown-linux-gnu.tar.gz"
               "LICENSE-MIT-$pkgver::https://raw.githubusercontent.com/guppy-rs/guppy/$_pkgname-$pkgver/LICENSE-MIT"
               "LICENSE-APACHE-$pkgver::https://raw.githubusercontent.com/guppy-rs/guppy/$_pkgname-$pkgver/LICENSE-APACHE")
sha256sums_x86_64=('699a3193a9bd1a8d914b970d3f50f3385f24fbd8b1294d0c0ff31fbe7c2c9f48'
                   'a07ed064ba702ac8a8398823a32ec32b701c274df8427a96b0acb125d38371e4'
                   'a60eea817514531668d7e00765731449fe14d059d3249e0bc93b36de45f759f2')
sha256sums_aarch64=('c92f6c556e84f00da1ea0a26217eea5be3d701f1ee9d24a04066a46b65886fbc'
                    'a07ed064ba702ac8a8398823a32ec32b701c274df8427a96b0acb125d38371e4'
                    'a60eea817514531668d7e00765731449fe14d059d3249e0bc93b36de45f759f2')
options=('!debug')

package() {
  cd "$srcdir"

  install -Dm755 "$_pkgname" "$pkgdir/usr/bin/$_pkgname"
  install -Dm644 "LICENSE-MIT-$pkgver" "$pkgdir/usr/share/licenses/$pkgname/LICENSE-MIT"
  install -Dm644 "LICENSE-APACHE-$pkgver" "$pkgdir/usr/share/licenses/$pkgname/LICENSE-APACHE"
}
