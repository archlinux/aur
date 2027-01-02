# Maintainer: HttpAnimations
pkgname=devinorium-git
_pkgname=devinorium
pkgver=0.157.2.r10.g4e377517
pkgrel=1
pkgdesc="Self-hosted web UI for AI coding agents - desktop client (git build)"
arch=('x86_64')
url="https://gitlab.com/HttpAnimations/devinorium"
license=('AGPL-3.0-only')
options=('!lto')
depends=('gtk3' 'webkit2gtk-4.1' 'glibc' 'gcc-libs' 'git' 'libxkbcommon' 'mesa' 'wayland' 'libxcb' 'libdrm')
makedepends=('cargo' 'git' 'clang' 'cmake' 'ninja' 'pkgconf' 'unzip' 'zip' 'curl' 'libpipewire' 'libxcb' 'libxkbcommon' 'wayland' 'libglvnd' 'mesa' 'libdrm')
optdepends=('openssh: clone repositories over SSH'
            'xdg-utils: open URLs from the app'
            'zenity: native file dialogs')
provides=('devinorium')
conflicts=('devinorium')
_flutterver=3.47.7
source=("git+https://gitlab.com/HttpAnimations/devinorium.git"
        "flutter_linux_${_flutterver}-stable.tar.xz::https://storage.googleapis.com/flutter_infra_release/releases/stable/linux/flutter_linux_${_flutterver}-stable.tar.xz"
        "devinorium.desktop"
        "devinorium.svg")
sha256sums=('SKIP'
            'af7455f540df951184c7953fbe3cf884766e7541dacf8571f9f582db03dd6230'
            'SKIP'
            'SKIP')

pkgver() {
  cd "$_pkgname"
  local ver
  ver=$(git describe --long --tags 2>/dev/null || true)
  if [ -n "$ver" ]; then
    printf '%s' "$ver" | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
  else
    printf '0.0.0.r%s.g%s' "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
  fi
}

build() {
  export PATH="$srcdir/flutter/bin:$PATH"
  export PUB_CACHE="$srcdir/pub-cache"
  export CARGO_HOME="$srcdir/cargo-home"
  flutter config --no-analytics >/dev/null 2>&1 || true
  flutter precache --linux >/dev/null

  cd "$_pkgname"
  ./scripts/build-flutter.sh
  cargo build --release --locked

  cd flutter
  flutter build linux --release
  install -Dm755 ../target/release/devinorium build/linux/x64/release/bundle/server/devinorium
}

package() {
  cd "$_pkgname"
  install -d "$pkgdir/opt/devinorium"
  cp -a flutter/build/linux/x64/release/bundle/. "$pkgdir/opt/devinorium/"

  install -d "$pkgdir/usr/bin"
  ln -s /opt/devinorium/devinorium_frontend "$pkgdir/usr/bin/devinorium"

  install -Dm644 "$srcdir/devinorium.desktop" "$pkgdir/usr/share/applications/gitlab.openlyst.devinorium.desktop"
  install -Dm644 "$srcdir/devinorium.svg" "$pkgdir/usr/share/icons/hicolor/scalable/apps/devinorium.svg"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
