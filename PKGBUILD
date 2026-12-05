# Maintainer: LIghtJUNction (https://github.com/LIghtJUNction)
pkgname=ssmcp-git
pkgver=0.12.15.r2104.g1fb88d17
pkgrel=1
pkgdesc='Publish local MCP servers, CLI tools, skills, and files over HTTPS'
arch=('x86_64' 'aarch64')
url='https://github.com/LIghtJUNction/ssmcp'
license=('MIT')
depends=('glibc' 'libgcc_s.so')
makedepends=('cargo' 'git')
optdepends=('systemd: system and user service management'
            'polkit: system service and configuration authorization in Omarchy')
provides=('ssmcp')
conflicts=('ssmcp' 'ssmcp-bin')
# Cargo applies Rust LTO. Avoid applying makepkg's C LTO to ring.
options=('!debug' '!lto')
source=("ssmcp::git+$url.git")
sha256sums=('SKIP')

pkgver() {
  cd "$srcdir/ssmcp"
  local version
  version=$(sed -n 's/^version = "\([^"]*\)"$/\1/p' Cargo.toml | head -n 1)
  printf '%s.r%s.g%s' "$version" "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

prepare() {
  cd "$srcdir/ssmcp"
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/^host: //p')"
}

build() {
  cd "$srcdir/ssmcp"
  cargo build --frozen --release --bins --target-dir "${CARGO_TARGET_DIR:-target}"
}

check() {
  cd "$srcdir/ssmcp"
  cargo test --frozen --target-dir "${CARGO_TARGET_DIR:-target}"
}

package() {
  cd "$srcdir/ssmcp"
  make install-built install-systemd PREFIX=/usr DESTDIR="$pkgdir" CARGO_TARGET_DIR="${CARGO_TARGET_DIR:-target}"
  install -Dm644 -t "$pkgdir/usr/share/ssmcp/omarchy" packaging/omarchy/*.{qml,js,json}
  install -Dm644 -t "$pkgdir/usr/share/ssmcp/omarchy/i18n" packaging/omarchy/i18n/*.json
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 -t "$pkgdir/usr/share/doc/ssmcp" README.md README.zh-CN.md
}
