# Maintainer: Chris <goabonga@pm.me>

pkgname=pass-gpd
pkgver=0.1.0
pkgrel=1
pkgdesc='Terminal password and OTP manager compatible with the pass password store'
arch=('x86_64' 'aarch64')
url='https://github.com/goabonga/pass-gpd'
license=('MIT')
depends=('ctui>=0.2.0' 'ncurses' 'json-c' 'gnupg' 'gpgme' 'libgpg-error' 'libgcrypt'
         'qrencode' 'libgit2' 'libxcb' 'wayland' 'glibc' 'libgcc' 'libstdc++')
makedepends=('pkgconf' 'toml11' 'wayland-protocols')
checkdepends=('python' 'git')
options=('!debug')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
# First release: run updpkgsums once v$pkgver is published on GitHub.
sha256sums=('63fa5fa2f141f51b57f25908f2ca2fe20439810a24c33edb16144a139faf8988')

build() {
  cd "$pkgname-$pkgver"
  # WERROR=: a newer compiler must not fail the package on a warning.
  make WERROR= all
}

check() {
  cd "$pkgname-$pkgver"
  # The sanitizers are a development option of upstream.
  make WERROR= SANITIZE= test
}

package() {
  cd "$pkgname-$pkgver"
  make WERROR= install DESTDIR="$pkgdir" PREFIX=/usr
  install -Dm644 README.md -t "$pkgdir/usr/share/doc/$pkgname/"
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"
}
