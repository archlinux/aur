# Maintainer: sigurd4 <sigurd dot spangelo at gmail dot com>

_pkgname=enneagram
pkgname="$_pkgname-git"
pkgver=1.3.1.4230eaa
pkgrel=1
pkgdesc="An exploration into the enneagram. (git version)"
url="https://github.com/sigurd4/$_pkgname"
arch=('x86_64' 'armv7h' 'aarch64')
license=('GPL-3.0-only')
depends=()
makedepends=('git' 'rust' 'base-devel')
provides=("$_pkgname")
conflicts=("$_pkgname")
source=("git+$url.git")
sha256sums=('SKIP')

pkgver() {
  cd "$srcdir/$_pkgname"
  echo "$(cargo pkgid | sed "s/^.*#//g").$(git describe --long --tags --always | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g')"
}

prepare() {
  cd "$srcdir/$_pkgname"
  mkdir -p "$srcdir/.config"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "$srcdir/$_pkgname"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release --all-features 
} 

check() {
  cd "$srcdir/$_pkgname"
  export XDG_CONFIG_HOME="$srcdir/.config"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo test --release --frozen -- --skip "config"
}

package() {
  cd "$srcdir/$_pkgname"
  install -Dm0755 "target/release/$_pkgname" -t "$pkgdir/usr/bin/"
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$_pkgname/"
  install -Dm644 README.md -t "$pkgdir/usr/share/doc/$_pkgname/"
}
