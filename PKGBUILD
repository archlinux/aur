# Maintainer: Sam M

pkgname=xur-git
_pkgname=xur
pkgver=0.3.0.r0.g228ea30
pkgrel=1
pkgdesc='The Xur programming language, plus xur-stub for injecting .xur scripts into processes (git version)'
arch=('x86_64')
url='https://xur.sh/'
license=('MIT OR Apache-2.0')
makedepends=('cargo' 'git')
provides=("$_pkgname=${pkgver%%.r*}")
conflicts=("$_pkgname")
options=('!lto')
source=("$_pkgname::git+https://github.com/pigeonhands/$_pkgname.git")
sha256sums=('SKIP')

pkgver() {
  cd "$_pkgname"
  git describe --long --tags --abbrev=7 | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

prepare() {
  cd "$_pkgname"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc --print host-tuple)"
}

build() {
  cd "$_pkgname"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  # Built separately (as the release workflow does) so feature unification
  # between the CLI and the stub doesn't change either.
  cargo build --frozen --release -p xur --all-features
  cargo build --frozen --release -p xur-stub --all-features
}

package() {
  cd "$_pkgname"

  install -Dm755 target/release/xur -t "$pkgdir/usr/bin/"

  # `xur stub` looks for the stub in /usr/lib/xur/ (among other places).
  install -Dm755 target/release/libxur_stub.so -t "$pkgdir/usr/lib/$_pkgname/"

  install -Dm644 doc/man/man1/*.1 -t "$pkgdir/usr/share/man/man1/"
  install -Dm644 doc/man/man7/*.7 -t "$pkgdir/usr/share/man/man7/"

  install -d "$pkgdir/usr/share/$_pkgname"
  cp -r --no-preserve=mode,ownership xur-stub/example "$pkgdir/usr/share/$_pkgname/"
}
