# Maintainer: LIghtJUNction (https://github.com/LIghtJUNction)
pkgname=ssmcp
pkgver=0.12.9
pkgrel=1
pkgdesc='Mount and forward local MCP services over HTTPS'
arch=('x86_64' 'aarch64')
url='https://github.com/LIghtJUNction/ssmcp'
license=('MIT')
depends=('glibc' 'libgcc_s.so')
makedepends=('cargo')
optdepends=('systemd: system and user service management'
            'polkit: system service and configuration authorization in Omarchy')
# Cargo applies Rust LTO. Avoid applying makepkg's C LTO to ring.
options=('!debug' '!lto')
source=("$url/releases/download/v$pkgver/ssmcp-$pkgver-source.tar.gz")
sha256sums=('3156a1dc93b0f16f602a0b35df6ec9fb01e19b4d21bc20949cf2bb5f61c4ec26')

prepare() {
  cd "$srcdir/ssmcp-$pkgver"
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/^host: //p')"
}

build() {
  cd "$srcdir/ssmcp-$pkgver"
  cargo build --frozen --release --bins --target-dir target
}

check() {
  cd "$srcdir/ssmcp-$pkgver"
  cargo test --frozen --target-dir target
}

package() {
  cd "$srcdir/ssmcp-$pkgver"
  install -Dm755 target/release/ssmcp "$pkgdir/usr/bin/ssmcp"
  install -Dm755 target/release/ssmcpd "$pkgdir/usr/bin/ssmcpd"
  make install-systemd PREFIX=/usr DESTDIR="$pkgdir"
  install -Dm644 -t "$pkgdir/usr/share/ssmcp/omarchy" packaging/omarchy/*.{qml,js,json}
  install -Dm644 -t "$pkgdir/usr/share/ssmcp/omarchy/i18n" packaging/omarchy/i18n/*.json
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 -t "$pkgdir/usr/share/doc/ssmcp" README.md README.zh-CN.md
}
