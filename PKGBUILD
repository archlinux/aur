# Maintainer: Vendetta1871 <conqueror.v.v.v.v.v@gmail.com>
pkgname=nvtray
pkgver=0.4.0
pkgrel=1
pkgdesc="NVIDIA GPU activity tray icon (StatusNotifierItem), like the classic Windows GPU Activity icon"
arch=('x86_64')
url="https://github.com/Vendetta1871/nvtray"
license=('GPL-3.0-or-later')
depends=('nvidia-utils' 'polkit' 'psmisc' 'kmod')
makedepends=('cargo')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz"
        "nvtray.desktop")
sha256sums=('0a4239dbc6b51022118db5153f7708fa3ba916ab9abef189946140333b7c970a'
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
