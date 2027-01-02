# Maintainer: kc01-8 <kc01-8@users.noreply.github.com>
pkgname=aide-git
pkgver=0.1.13
pkgrel=1
pkgdesc='Run Claude Code agents side by side, latest code (not the intrusion detection tool)'
arch=('x86_64')
url='https://github.com/kc01-8/AIDE'
license=('GPL-3.0-or-later')
depends=('git' 'glibc' 'gcc-libs' 'libx11' 'libxcursor' 'libxi' 'libxkbcommon' 'libxkbcommon-x11' 'shpool' 'wayland')
makedepends=('cargo')
optdepends=('claude-code: the agents' 'xdg-utils: open files from the settings')
conflicts=('aide')
options=('!lto' '!debug')
source=("aide::git+$url.git")
sha256sums=('SKIP')

pkgver() {
  cd aide
  printf '%s.r%s.g%s' "$(sed -n 's/^version = "\(.*\)"/\1/p' aide/Cargo.toml | head -1)" "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

prepare() {
  cd aide/aide
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd aide/aide
  export CARGO_TARGET_DIR=target
  cargo build --release --frozen
}

check() {
  cd aide/aide
  export CARGO_TARGET_DIR=target
  cargo test --release --frozen
}

package() {
  cd aide
  install -Dm755 aide/target/release/aide "$pkgdir/usr/bin/aide"
  install -Dm644 packaging/aide.desktop "$pkgdir/usr/share/applications/aide.desktop"
  install -Dm644 aide/icon.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/aide.svg"
  install -Dm644 aide/icon.png "$pkgdir/usr/share/icons/hicolor/256x256/apps/aide.png"
  install -Dm644 NOTICE "$pkgdir/usr/share/licenses/$pkgname/NOTICE"
  install -Dm644 aide/fonts/OFL.txt "$pkgdir/usr/share/licenses/$pkgname/OFL.txt"
  install -Dm644 DOCS/USER_MANUAL.md "$pkgdir/usr/share/doc/$pkgname/USER_MANUAL.md"
}
