# Maintainer: HttpAnimations
pkgname=devinorium
pkgver=0.154.0
pkgrel=1
pkgdesc="Self-hosted web UI for AI coding agents - desktop client"
arch=('x86_64')
url="https://gitlab.com/HttpAnimations/devinorium"
license=('AGPL-3.0-only')
options=('!lto')
depends=('gtk3' 'webkit2gtk-4.1' 'glibc' 'gcc-libs' 'git' 'libxkbcommon' 'mesa' 'wayland' 'libxcb' 'libdrm')
makedepends=('cargo' 'git' 'clang' 'cmake' 'ninja' 'pkgconf' 'unzip' 'zip' 'curl' 'libpipewire' 'libxcb' 'libxkbcommon' 'wayland' 'libglvnd' 'mesa' 'libdrm')
optdepends=('openssh: clone repositories over SSH'
            'xdg-utils: open URLs from the app'
            'zenity: native file dialogs')
_flutterver=3.47.7
source=("devinorium-v$pkgver.tar.gz::https://github.com/justacalico/devinorium/releases/download/v$pkgver/devinorium-v$pkgver-source.tar.gz"
        "flutter_linux_${_flutterver}-stable.tar.xz::https://storage.googleapis.com/flutter_infra_release/releases/stable/linux/flutter_linux_${_flutterver}-stable.tar.xz"
        "devinorium.desktop"
        "devinorium.svg")
sha256sums=('8e0f16da86d0f64fc59be9fc204cd2abbb46b7a0abcad5b56b6aa32e9a10b516'
            'af7455f540df951184c7953fbe3cf884766e7541dacf8571f9f582db03dd6230'
            'SKIP'
            'SKIP')

build() {
  export PATH="$srcdir/flutter/bin:$PATH"
  export PUB_CACHE="$srcdir/pub-cache"
  export CARGO_HOME="$srcdir/cargo-home"
  flutter config --no-analytics >/dev/null 2>&1 || true
  flutter precache --linux >/dev/null

  cd "$pkgname-$pkgver"
  ./scripts/build-flutter.sh
  cargo build --release --locked

  cd flutter
  flutter build linux --release
  dart compile exe bin/devinorium_tui.dart -o "$srcdir/devinorium-tui"
  install -Dm755 ../target/release/devinorium build/linux/x64/release/bundle/server/devinorium
  install -Dm755 "$srcdir/devinorium-tui" build/linux/x64/release/bundle/devinorium-tui
}

package() {
  cd "$pkgname-$pkgver"
  install -d "$pkgdir/opt/devinorium"
  cp -a flutter/build/linux/x64/release/bundle/. "$pkgdir/opt/devinorium/"

  install -d "$pkgdir/usr/bin"
  ln -s /opt/devinorium/devinorium_frontend "$pkgdir/usr/bin/devinorium"
  ln -s /opt/devinorium/devinorium-tui "$pkgdir/usr/bin/devinorium-tui"

  install -Dm644 "$srcdir/devinorium.desktop" "$pkgdir/usr/share/applications/gitlab.openlyst.devinorium.desktop"
  install -Dm644 "$srcdir/devinorium.svg" "$pkgdir/usr/share/icons/hicolor/scalable/apps/devinorium.svg"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
