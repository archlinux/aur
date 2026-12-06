# Maintainer: 0x2501 <0x2501@sol740.net>
pkgname=tvmv-git
pkgver=0.7.0.r2.gf5215b0
pkgrel=1
pkgdesc='Command-line tool to bulk-rename TV episode files with minimal fuss'
arch=('x86_64')
url='https://github.com/keithfancher/tvmv'
license=('GPL-3.0-or-later')
depends=('glibc' 'gmp' 'zlib')
makedepends=('git' 'stack')
provides=('tvmv')
conflicts=('tvmv')
source=("git+${url}.git#branch=master")
sha256sums=('SKIP')

pkgver() {
  cd "$srcdir/tvmv"
  git describe --long --tags --abbrev=7 | sed 's/\([^-]*-g\)/r\1/;s/-/./g'
}

build() {
  export STACK_ROOT="$srcdir/stack-root"
  export GHCRTS="${GHCRTS:--A32m}"

  local ghc_jobs
  ghc_jobs=$(nproc)
  if (( ghc_jobs > 8 )); then
    ghc_jobs=8
  fi

  cd "$srcdir/tvmv"
  stack --no-terminal \
    --local-bin-path "$PWD" \
    build \
    --copy-bins \
    --no-library-stripping \
    --no-executable-stripping \
    --ghc-options="-j${ghc_jobs} -optl-Wl,-z,relro,-z,now" \
    tvmv:exe:tvmv
}

package() {
  install -Dm755 "$srcdir/tvmv/tvmv" "$pkgdir/usr/bin/tvmv"
}
