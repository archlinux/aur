# Maintainer: ohemilyy <luna@pawful.dev>
pkgname=astra-authenticator-git
pkgver=r112.4ccd213
pkgrel=1
pkgdesc='Two-factor authenticator with an encrypted local vault and optional end-to-end encrypted sync (early development)'
arch=('x86_64')
url='https://github.com/LunarLabsLLC/Astra'
license=('LicenseRef-LOSL-1.0')
depends=('cairo' 'dbus' 'gdk-pixbuf2' 'glib2' 'glibc' 'gtk3' 'hicolor-icon-theme' 'libayatana-appindicator' 'libgcc' 'libsoup3' 'openssl' 'org.freedesktop.secrets' 'webkit2gtk-4.1')
makedepends=('cargo' 'git')
provides=('astra-authenticator')
conflicts=('astra-authenticator')
options=('!debug' '!lto')
source=("git+$url.git")
sha256sums=('SKIP')

pkgver() {
  cd Astra
  printf 'r%s.%s' "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

prepare() {
  export CARGO_HOME="$srcdir/cargo"
  cd Astra/apps/desktop/src-tauri
  cargo fetch --locked --target "$CARCH-unknown-linux-gnu"
}

build() {
  export CARGO_HOME="$srcdir/cargo" CARGO_TARGET_DIR="$srcdir/target"
  export RUSTFLAGS="$RUSTFLAGS --remap-path-prefix=$srcdir=/build"
  cd Astra/apps/desktop/src-tauri
  cargo build --release --frozen
}

package() {
  install -Dm755 target/release/astra-desktop -t "$pkgdir/usr/bin"
  install -Dm644 Astra/LICENSE -t "$pkgdir/usr/share/licenses/$pkgname"
  cd Astra/apps/desktop/src-tauri
  install -Dm644 gg.scala.astra.desktop -t "$pkgdir/usr/share/applications"
  local _icons="$pkgdir/usr/share/icons/hicolor"
  install -Dm644 icons/hicolor/gg.scala.astra.svg -t "$_icons/scalable/apps"
  install -Dm644 icons/hicolor/gg.scala.astra-symbolic.svg -t "$_icons/symbolic/apps"
  install -Dm644 icons/hicolor/gg.scala.astra-48.png "$_icons/48x48/apps/gg.scala.astra.png"
  install -Dm644 icons/hicolor/gg.scala.astra-256.png "$_icons/256x256/apps/gg.scala.astra.png"
}
