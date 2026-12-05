# Maintainer: Luca Sandrock

pkgname=bisemutium-git
_pkgname=bisemutium
pkgver=r1.cfae776
pkgrel=1
pkgdesc='Grows mathematical structures into the free space of LaTeX pages (LuaLaTeX package)'
arch=('x86_64' 'aarch64')
url='https://github.com/lsck0/bisemutium'
license=('MIT')
depends=('libgcc' 'glibc' 'texlive-luatex' 'texlive-latex')
makedepends=('cargo' 'git')
provides=("$_pkgname")
conflicts=("$_pkgname")
source=("git+$url.git")
sha256sums=('SKIP')

_texdir=usr/share/texmf-dist/tex/lualatex/$_pkgname

pkgver() {
  cd "$_pkgname"
  printf 'r%s.%s' "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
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
  cargo build --frozen --release
}

package() {
  cd "$_pkgname"
  install -Dm755 target/release/libbisemutium.so -t "$pkgdir/usr/lib"
  install -Dm644 include/bisemutium.h -t "$pkgdir/usr/include"
  install -Dm644 tex/bisemutium.sty tex/bisemutium.lua -t "$pkgdir/$_texdir"
  ln -s /usr/lib/libbisemutium.so "$pkgdir/$_texdir/libbisemutium.so"
  ln -s /usr/include/bisemutium.h "$pkgdir/$_texdir/bisemutium.h"
  install -Dm644 README.md -t "$pkgdir/usr/share/doc/$_pkgname"
  install -Dm644 examples/demo.tex examples/try.tex -t "$pkgdir/usr/share/doc/$_pkgname/examples"
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname"
}
