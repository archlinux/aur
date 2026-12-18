# maintainer: asitos @ https://github.com/asitos
# PKGBUILD
pkgname=haj
pkgver=0.4.0
pkgrel=1
pkgdesc="the beautiful, cross-distro package manager and tui."
arch=('x86_64')
url="https://github.com/asitos/haj"
license=('GPL-3.0-or-later')
depends=('pacman' 'libalpm.so')
optdepends=(
  'display3d: 3d spinning shark animation in tui'
  'pacman-contrib: paccache -k cache retention'
)
makedepends=('cargo' 'pkgconf')
options=(!lto)
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('c1af7422a3d837058d657ee5c7288163f722b3b1f80e4fb703a57a0e4bfc2437')

build() {
  cd "$pkgname-$pkgver"
  cargo build --release --locked
}

package() {
  cd "$pkgname-$pkgver"
  install -Dm755 "target/release/haj" "$pkgdir/usr/bin/haj"
  install -Dm644 "LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 "man/haj.1" "$pkgdir/usr/share/man/man1/haj.1"

  # autocompletions
  install -Dm644 <( "$pkgdir/usr/bin/haj" completions fish ) \
      "$pkgdir/usr/share/fish/vendor_completions.d/haj.fish"
  install -Dm644 <( "$pkgdir/usr/bin/haj" completions zsh ) \
      "$pkgdir/usr/share/zsh/site-functions/_haj"
  install -Dm644 <( "$pkgdir/usr/bin/haj" completions bash ) \
      "$pkgdir/usr/share/bash-completion/completions/haj"
}
