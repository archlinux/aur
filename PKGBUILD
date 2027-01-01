# Maintainer: SHORiN-KiWATA <fcl709@outlook.com>
pkgname=mi-agent-desktop
pkgver=0.0.1
pkgrel=1
pkgdesc='mi agent: native desktop app for mi, an AI agent. Opens instantly, light and fast'
arch=('x86_64')
url='https://github.com/miyu-agent/mi-agent-desktop'
license=('AGPL-3.0-or-later')
depends=('glibc' 'libgcc' 'wayland' 'fontconfig' 'freetype2' 'harfbuzz' 'libxkbcommon' 'hicolor-icon-theme')
makedepends=('cargo' 'git' 'lld')
optdepends=('mi-agent: required to talk to models, unless mi is in ~/.local/bin'
            'git: show what each turn changed, and the Git page'
            'vulkan-driver: draw with the GPU'
            'google-chrome: web pages beside the conversation'
            'chromium: the same'
            'libjpeg-turbo: show those pages'
            'xdg-desktop-portal: choose files and folders'
            'xdg-utils: open links and folders'
            'librsvg: show SVG pictures, formulas and diagrams'
            'gdk-pixbuf2: show other pictures'
            'curl: titles and icons of links, and pictures on the web'
            'imagemagick: attach pictures that are too large, or of a kind models cannot read'
            'ttf-nerd-fonts-symbols: the same icons for steps as in the terminal')
# What it was called before.
provides=("litemiyu-desktop=$pkgver")
conflicts=('litemiyu-desktop')
replaces=('litemiyu-desktop')
source=("git+$url.git#tag=v$pkgver")
sha256sums=('d93a64f5683366e8808c9c6df691a920a6fec299c6920893cc5799b66f0f64a3')
options=('!debug' '!lto')

prepare() {
  cd "$pkgname"
  export RUSTUP_TOOLCHAIN=stable
  local at
  for at in . figures web; do (cd "$at" && cargo fetch --locked --target "$CARCH-unknown-linux-gnu"); done
}

build() {
  cd "$pkgname"
  export RUSTUP_TOOLCHAIN=stable CARGO_TARGET_DIR="$PWD/target" CARGO_NET_OFFLINE=true
  packaging/build.sh
}

package() {
  cd "$pkgname"
  CARGO_TARGET_DIR="$PWD/target" packaging/install.sh "$pkgdir"
}
