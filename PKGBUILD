# Maintainer: LIghtJUNction (https://github.com/LIghtJUNction)
pkgname=ssmcp
pkgver=0.30.18
pkgrel=1
pkgdesc='Mount and forward local MCP services over HTTPS'
arch=('x86_64' 'aarch64')
url='https://github.com/LIghtJUNction/ssmcp'
license=('MIT' 'Apache-2.0')
depends=('glibc' 'libgcc_s.so')
makedepends=('cargo')
optdepends=('systemd: system and user service management'
            'polkit: system service and configuration authorization in Omarchy'
            'fuse3: native MCP filesystem mounting'
            'bash: MCP filesystem tool wrappers')
# Cargo applies Rust LTO. Avoid applying makepkg's C LTO to ring.
options=('!debug' '!lto')
source=("$url/releases/download/v$pkgver/ssmcp-$pkgver-source.tar.gz")
sha256sums=('2f48e5bc84968a8df2dd702935b39798267dda0be978c5a9c9f56490934ffe94')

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

# The tagged 0.30.1 editor referenced a removed completion table.
if [[ $pkgver == 0.30.1 ]]; then
  source+=("ConfigSyntax-$pkgver.js::https://raw.githubusercontent.com/LIghtJUNction/ssmcp/03dc6df17b7a83a33e8527cea71359d8584230a8/packaging/omarchy/ConfigSyntax.js")
  sha256sums+=('bdf1b74bfa5abf00f34c22ecc1176840cfba4a60326af0aaf107203998a36848')
fi

package() {
  cd "$srcdir/ssmcp-$pkgver"
  install -Dm755 target/release/ssmcp "$pkgdir/usr/bin/ssmcp"
  install -Dm755 target/release/ssmcpd "$pkgdir/usr/bin/ssmcpd"
  make install-systemd PREFIX=/usr DESTDIR="$pkgdir"
  install -Dm644 -t "$pkgdir/usr/share/ssmcp/omarchy" packaging/omarchy/*.{qml,js,json}
  if [[ $pkgver == 0.30.1 ]]; then
    install -Dm644 "$srcdir/ConfigSyntax-$pkgver.js" "$pkgdir/usr/share/ssmcp/omarchy/ConfigSyntax.js"
  fi
  install -Dm644 -t "$pkgdir/usr/share/ssmcp/omarchy/i18n" packaging/omarchy/i18n/*.json
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 -t "$pkgdir/usr/share/licenses/$pkgname/mcpfs" vendor/mcpfs/LICENSE vendor/mcpfs/NOTICE vendor/mcpfs/README.ssmcp.md
  install -Dm644 -t "$pkgdir/usr/share/doc/ssmcp" README.md README.zh-CN.md
}
