# Maintainer: ~grassblock <i [at] gb0 [dot] dev>

pkgname=gb-cli-exp-git
_pkgname=gb-cli-exp
_binname=gb
pkgver=v1.3.0.r0.g6148fe0
pkgrel=1
pkgdesc="gb is a cli tool for everyday tasks (experimental version)"
url="https://codefloe.com/grassblock/gb.rs"
arch=(x86_64)
license=(MPL-2.0)
provides=(gb)
replaces=(gb-cli-exp)
conflicts=(gb-cli gb-cli-git gb-cli-exp)
depends=(libgcc # libgcc_s.so
         glibc # libc.so libm.so
         )
checkdepends=(kconfig qt6-tools)
makedepends=(cargo git)
source=("${_pkgname}::git+${url}")
sha256sums=('SKIP')
b2sums=('SKIP')

pkgver() {
    cd "${_pkgname}"
    git describe --long --tags | sed 's/\([^-]*-g\)/r\1/;s/-/./g'
}

prepare() {
  cd "${_pkgname}"
  cargo fetch --locked --target "$(rustc --print host-tuple)"
}

build() {
  cd "${_pkgname}"
  CFLAGS+=' -ffat-lto-objects'
  cargo build --frozen --release
}

check() {
  cd "${_pkgname}"
  cargo test --frozen
}


package() {
  cd "${_pkgname}"
  install -Dm755 "target/release/${_binname}" "${pkgdir}/usr/bin/${_binname}"
}

# vim: ts=2 sw=2 et:

