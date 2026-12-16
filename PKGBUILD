# Maintainer: y0sif <https://github.com/y0sif>
_pkgname=distrohop
pkgname=distrohop-git
pkgver=0.1.0.r0.g3e070a1
pkgrel=1
pkgdesc='Distro hop without reinstalling'
arch=(x86_64)
url='https://github.com/y0sif/distrohop'
license=(MIT)
depends=(gcc-libs glibc libvirt qemu-desktop edk2-ovmf passt openssh tmux)
makedepends=(git cargo)
optdepends=(
  'podman: bootc targets'
  'bootc-bcvk: bootc targets'
  'curl: disk targets'
  'libisoburn: disk targets'
  'openssl: disk targets'
  'virt-manager: to see a VM screen'
  'virt-viewer: to see a VM screen'
)
provides=($_pkgname)
conflicts=($_pkgname distrohop-bin)
source=("git+$url.git")
sha256sums=('SKIP')

pkgver() {
  cd $_pkgname
  git describe --long --tags --abbrev=7 | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

prepare() {
  cd $_pkgname
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd $_pkgname
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release
}

check() {
  cd $_pkgname
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo test --frozen
}

package() {
  cd $_pkgname
  install -Dm755 target/release/$_pkgname "$pkgdir/usr/bin/$_pkgname"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
