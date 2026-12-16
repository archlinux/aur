pkgname=essc-git
pkgver=nightly.r0.g7e1073c
pkgrel=1
pkgdesc="Universal, ultra-lightweight hybrid systems programming language (E// compiler and bytecode VM)"
arch=('x86_64' 'i686' 'aarch64' 'riscv64')
url="https://github.com/AndresDev859674/e-lang"
license=('GPL-3.0-only')
options=('!debug')
depends=('nasm' 'binutils')
makedepends=('git' 'gcc' 'make')
provides=('essc' 'essvm')
conflicts=('essc' 'essvm')
source=("$pkgname::git+https://github.com/AndresDev859674/e-lang.git")
sha256sums=('SKIP')

pkgver() {
  cd "$srcdir/$pkgname"
  if git describe --long --tags >/dev/null 2>&1; then
    git describe --long --tags | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
  else
    ver=$(grep -oP 'release-\K[0-9.]+' README.md | head -n1)
    printf "%s.r%s.g%s" "${ver:-0.1.0}" "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
  fi
}

build() {
  cd "$srcdir/$pkgname"
  make clean
  make
}

check() {
  cd "$srcdir/$pkgname"
  make test-apps test-tools
}

package() {
  cd "$srcdir/$pkgname"
  install -Dm755 essc "$pkgdir/usr/bin/essc"
  install -Dm755 essvm "$pkgdir/usr/bin/essvm"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
  cp -r docs releases tools "$pkgdir/usr/share/doc/$pkgname/"
}
