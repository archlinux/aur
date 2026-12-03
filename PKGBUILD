# Maintainer: WaylandShot contributors <https://github.com/vanlueckn/WaylandShot>
# Updated automatically by the release workflow (.github/workflows/release.yml).
pkgname=waylandshot
pkgver=0.1.2
pkgrel=1
pkgdesc='ShareX-style screenshot, screen recording and upload tool for Wayland'
arch=('x86_64' 'aarch64')
url='https://github.com/vanlueckn/WaylandShot'
license=('MIT')
depends=('cairo' 'glib2' 'glibc' 'graphene' 'gtk4' 'gtk4-layer-shell' 'hicolor-icon-theme'
         'libadwaita' 'libgcc' 'openssl' 'pango' 'wayland' 'zlib')
makedepends=('cargo' 'clang' 'mold' 'pkgconf')
# C dependencies (libssh2, aws-lc) built with GCC LTO cannot be linked into the Rust binary.
options=('!lto')
optdepends=('grim: capture on wlroots compositors (Hyprland, Sway, niri)'
            'xdg-desktop-portal: capture on KDE/GNOME and global shortcuts'
            'wf-recorder: screen recording'
            'wl-screenrec: screen recording'
            'gpu-screen-recorder: screen recording'
            'ffmpeg: GIF recording, video converter and thumbnails'
            'tesseract: OCR'
            'ydotool: automatic scrolling in scrolling capture'
            'wlrctl: automatic scrolling in scrolling capture'
            'wl-clipboard: clipboard fallback'
            'libcanberra: capture sound')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('3b7f14402ea4fe7ecc26fd108c3dfd2b68999cdcae9c72fb379020070bed4d0c')
_src=WaylandShot-$pkgver
_id=io.github.vanlueckn.WaylandShot

prepare() {
  cd "$_src"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "$_src"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --profile dist
}

package() {
  cd "$_src"
  install -Dm755 target/dist/waylandshot "$pkgdir/usr/bin/waylandshot"
  install -Dm644 "data/$_id.desktop" -t "$pkgdir/usr/share/applications"
  install -Dm644 "data/$_id.svg" -t "$pkgdir/usr/share/icons/hicolor/scalable/apps"
  install -Dm644 "data/$_id.metainfo.xml" -t "$pkgdir/usr/share/metainfo"
  install -Dm644 "data/$_id.xml" -t "$pkgdir/usr/share/mime/packages"
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname"
  install -Dm644 README.md -t "$pkgdir/usr/share/doc/$pkgname"
}
