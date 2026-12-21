# Maintainer: KafCoppelia <k740677208@gmail.com>
pkgname=pebrel-git
pkgver=2.6.81.r333.gc751788a4
pkgrel=1
pkgdesc='GPU-accelerated terminal and SSH workspace (development version)'
arch=('x86_64')
url='https://github.com/Kuddev/pebrel'
license=('GPL-3.0-or-later')
depends=('fontconfig' 'glibc' 'hicolor-icon-theme' 'libgcc' 'libglvnd'
         'libstdc++' 'libxcb' 'libxkbcommon' 'libxkbcommon-x11' 'vulkan-driver'
         'vulkan-icd-loader' 'wayland' 'xdg-utils')
makedepends=('cmake' 'git' 'imagemagick' 'rustup')
optdepends=('dbus: native file dialogs via the desktop portal'
            'libsecret: SSH credential storage'
            'xdg-desktop-portal: Wayland desktop integration'
            'gst-plugins-base: video backgrounds, with gst-plugins-good and gst-libav'
            'gst-plugins-good: video backgrounds, with gst-plugins-base and gst-libav'
            'gst-libav: video backgrounds, with gst-plugins-base and gst-plugins-good')
provides=("pebrel=$pkgver")
conflicts=('pebrel')
options=('!debug' '!lto')
source=("git+$url.git")
sha256sums=('SKIP')

pkgver() {
  cd pebrel
  git describe --tags --long --match 'v[0-9]*' |
    sed -E 's/^v//;s/-([0-9]+)-g([0-9a-f]+)$/.r\1.g\2/;s/-/./g'
}

build() {
  cd pebrel
  cargo build --locked --release -p pebrel --bin pebrel -p pebrel_hook --bin pebrel-hook \
    --features pebrel/gpui-shell
}

package() {
  cd pebrel
  local _id=io.github.kuddev.pebrel
  install -Dm755 -t "$pkgdir/usr/bin" target/release/pebrel target/release/pebrel-hook
  install -Dm644 -t "$pkgdir/usr/share/applications" "packaging/linux/$_id.desktop"
  install -Dm644 -t "$pkgdir/usr/share/metainfo" "packaging/linux/$_id.metainfo.xml"
  install -d "$pkgdir/usr/share/icons/hicolor/256x256/apps"
  magick extra/logo/nebula.png -resize 256x256 "$pkgdir/usr/share/icons/hicolor/256x256/apps/$_id.png"
  install -Dm644 -t "$pkgdir/usr/share/licenses/$pkgname" LICENSE THIRD-PARTY-NOTICES licenses/*
  install -Dm644 extra/completions/pebrel.bash "$pkgdir/usr/share/bash-completion/completions/pebrel"
  install -Dm644 extra/completions/pebrel.fish "$pkgdir/usr/share/fish/vendor_completions.d/pebrel.fish"
  install -Dm644 -t "$pkgdir/usr/share/zsh/site-functions" extra/completions/_pebrel
}
