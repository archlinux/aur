# Maintainer: y0sif <https://github.com/y0sif>
pkgname=distrohop
pkgver=0.2.0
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
sha256sums=('2aaec81162a195c84ae65bd8b51d18050a79553fc127571e1327ae4c9482f3a1')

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
