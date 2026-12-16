# Maintainer: y0sif <https://github.com/y0sif>
pkgname=distrohop
pkgver=0.1.0
pkgrel=1
pkgdesc='Distro hop without reinstalling'
arch=(x86_64)
url='https://github.com/y0sif/distrohop'
license=(MIT)
depends=(gcc-libs glibc libvirt qemu-desktop edk2-ovmf passt openssh tmux)
makedepends=(cargo)
optdepends=(
  'podman: bootc targets'
  'bootc-bcvk: bootc targets'
  'curl: disk targets'
  'libisoburn: disk targets'
  'openssl: disk targets'
  'virt-manager: to see a VM screen'
  'virt-viewer: to see a VM screen'
)
conflicts=(distrohop-bin)
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('784073bc8f71a5e2c86751fa06c3a25583fd7bb83054834f382cc7c5f439cae2')

prepare() {
  cd $pkgname-$pkgver
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd $pkgname-$pkgver
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release
}

check() {
  cd $pkgname-$pkgver
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo test --frozen
}

package() {
  cd $pkgname-$pkgver
  install -Dm755 target/release/$pkgname "$pkgdir/usr/bin/$pkgname"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
