# Maintainer: Vendetta1871 <conqueror.v.v.v.v.v@gmail.com>
pkgname=nvtray
pkgver=0.4.1
pkgrel=1
pkgdesc="NVIDIA GPU activity tray icon (StatusNotifierItem), like the classic Windows GPU Activity icon"
arch=('x86_64')
url="https://github.com/Vendetta1871/nvtray"
license=('GPL-3.0-or-later')
depends=('nvidia-utils' 'polkit' 'psmisc' 'kmod')
makedepends=('cargo')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz"
        "nvtray.desktop")
sha256sums=('e5600fa27eb0d7f7d34796f102616ba83e703d1f278c526f9fcc9a057b089d2a'
            '7427c232b00876f6b5eb8ca5d26e4c2e2b7e4c09f5c8c4c66837836c85335dcd')

prepare() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release
}

package() {
  cd "$pkgname-$pkgver"
  install -Dm0755 "target/release/nvtray" -t "$pkgdir/usr/bin/"
  install -Dm0644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"
  install -Dm0644 "$srcdir/nvtray.desktop" -t "$pkgdir/usr/share/applications/"
  install -Dm0755 dist/nvtray-eject -t "$pkgdir/usr/lib/nvtray/"
  install -Dm0644 dist/io.github.vendetta1871.nvtray.policy -t "$pkgdir/usr/share/polkit-1/actions/"
}
