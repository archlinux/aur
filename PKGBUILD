# Maintainer: Umar Alfarouk <medrivia@gmail.com>

pkgname=relax-git
pkgver=r6700.dec2c5b01
pkgrel=1
pkgdesc="Live compiler and JIT runtime for Rust: runs Cargo packages straight from source"
arch=('x86_64' 'aarch64')
url="https://github.com/makepad/relax"
license=('MIT')
depends=('libgcc' 'openssl')
makedepends=('cargo' 'git')
options=('!debug')
source=("git+https://github.com/makepad/relax.git")
sha256sums=('SKIP')

pkgver() {
  cd "$srcdir/relax"
  printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

build() {
  cd "$srcdir/relax"
  cargo build --release -p relax-runner --bin relax
}

package() {
  cd "$srcdir/relax"

  # the binary reads its own relaxed Rust std from the checkout it was built
  # in: libs/relax/compiler/std, found three dirs above the executable
  # (compiler/src/lib.rs std_candidates_for_exe via current_exe, which
  # resolves symlinks). Keep the build layout under /usr/lib/relax and
  # symlink the launcher into /usr/bin.
  install -Dm755 target/release/relax "$pkgdir/usr/lib/relax/target/release/relax"
  rm -rf target .git
  cp -a . "$pkgdir/usr/lib/relax/"
  install -d "$pkgdir/usr/bin"
  ln -s /usr/lib/relax/target/release/relax "$pkgdir/usr/bin/relax"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
