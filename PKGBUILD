# Maintainer: qxb3 <qxbthree@gmail.com>
pkgname=tarpi-tract-onnx
pkgver=0.25.8
pkgrel=1
pkgdesc="Roleplay from the command line. (Tract + ONNX Runtime LocalOnnx runtimes)"
arch=('x86_64' 'aarch64' 'armv7h')
url="https://github.com/qxb3/tarpi"
license=('MIT')
depends=('glibc' 'gcc-libs')
makedepends=('cargo')
conflicts=('tarpi' 'tarpi-tract' 'tarpi-onnx' 'tarpi-bin' 'tarpi-bin-tract' 'tarpi-bin-onnx' 'tarpi-bin-tract-onnx')
provides=('tarpi')
source=("tarpi-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('60bd1cd0a4962848997d2deec80d759c2202f3bf567c04017e20b9f0b7673048')

build() {
  cd "tarpi-$pkgver"
  export CARGO_HOME="$srcdir/.cargo"
  # Arch's rustc defaults to lld, which drops ring's native asm archive at
  # link time (undefined ring_core_* symbols) under fat LTO; bfd (the
  # linker upstream rustc defaults to) links it correctly.
  export RUSTFLAGS="${RUSTFLAGS} -C link-arg=-fuse-ld=bfd"
  # makepkg's CFLAGS/CPPFLAGS are for C packages; ring's C/asm build
  # inherits them through the cc crate and produces broken objects
  # (undefined ring_core_* symbols at link time). Rust ignores them.
  unset CFLAGS CPPFLAGS
  cargo build --release --locked --features tract,onnx
}

check() {
  cd "tarpi-$pkgver"
  export CARGO_HOME="$srcdir/.cargo"
  export RUSTFLAGS="${RUSTFLAGS} -C link-arg=-fuse-ld=bfd"
  unset CFLAGS CPPFLAGS
  cargo test --release --locked --features tract,onnx
}

package() {
  cd "tarpi-$pkgver"
  install -Dm755 target/release/tarpi "$pkgdir/usr/bin/tarpi"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  if [ -e target/release/libwebgpu_dawn.so ]; then
    install -Dm755 target/release/libwebgpu_dawn.so "$pkgdir/usr/lib/libwebgpu_dawn.so"
  fi
}
