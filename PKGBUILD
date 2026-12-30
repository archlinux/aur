# Maintainer: Damjan Georgievski <gdamjan@gmail.com>
pkgname=runwasi-git
pkgver=r1980.600f2cf
pkgrel=1
pkgdesc='Facilitates running Wasm / WASI workloads managed by containerd'
arch=('x86_64')
url="https://github.com/containerd/runwasi"
license=('Apache-2.0')
depends=('glibc' 'libgcc' 'dbus' 'libseccomp' 'zstd' 'libstdc++')
makedepends=('pkgconf' 'make' 'cargo' 'clang' 'libelf' 'protobuf' 'cmake')
options=('!lto' '!debug')
source=("${pkgname}::git+https://github.com/containerd/runwasi.git")
sha256sums=('SKIP')

pkgver() {
  cd "$pkgname"
  printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

build() {
  cd "$pkgname"
  make build TARGET=x86_64-unknown-linux-gnu
}

# TODO: split packages
package() {
  cd "$pkgname"
  make install TARGET=x86_64-unknown-linux-gnu PREFIX="${pkgdir}/usr"
}
