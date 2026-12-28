# Maintainer: SHORiN-KiWATA <fcl709@outlook.com>
pkgname=bowu
pkgver=0.1.0
pkgrel=1
pkgdesc='Fast, Thunar-like file manager that follows your GTK theme'
arch=('x86_64')
url='https://github.com/Shorin-Linux/bowu'
license=('MIT')
depends=('glibc' 'wayland' 'fontconfig' 'freetype2' 'harfbuzz' 'libxkbcommon' 'librsvg' 'cairo' 'gdk-pixbuf2'
         'glib2' 'hicolor-icon-theme' 'util-linux' 'coreutils' '7zip' 'libarchive')
makedepends=('cargo' 'lld')
checkdepends=('adwaita-icon-theme' 'ttf-dejavu')
optdepends=('adwaita-icon-theme: icons where no other theme is installed'
            'xdg-desktop-portal: choose files for other programs'
            'systemd-libs: choose files for other programs'
            'vulkan-driver: draw with the GPU'
            'gvfs: network places'
            'gvfs-smb: Windows shares'
            'gvfs-mtp: Android phones'
            'udisks2: mount drives'
            'ffmpeg: video thumbnails, compression and GIFs'
            'poppler-glib: leaf through PDFs in the large preview'
            'mpv: play films and music in the large preview'
            'imagemagick: convert and paste pictures'
            'polkit: take ownership of files'
            'xdg-terminal-exec: open your default terminal')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('9a26309a89b7945411273da93af2ebcb41ab18ef22c70ea34cf1cae3d28753a3')
options=('!debug' '!lto')

prepare() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$CARCH-unknown-linux-gnu"
}

build() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable CARGO_TARGET_DIR=target BOWU_VERSION="$pkgver"
  export RUSTFLAGS="-Clink-arg=-fuse-ld=lld -Clink-arg=-Wl,-z,relro,-z,now,-z,pack-relative-relocs,--icf=all"
  cargo build --frozen --release --target "$CARCH-unknown-linux-gnu"
}

check() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable CARGO_TARGET_DIR=target
  cargo test --frozen --release
}

package() {
  cd "$pkgname-$pkgver"
  install -Dm755 "target/$CARCH-unknown-linux-gnu/release/bowu" -t "$pkgdir/usr/bin"
  install -Dm644 data/bowu.desktop data/bowu-chooser.desktop -t "$pkgdir/usr/share/applications"
  install -Dm644 data/bowu.portal -t "$pkgdir/usr/share/xdg-desktop-portal/portals"
  install -Dm644 data/org.freedesktop.impl.portal.desktop.bowu.service -t "$pkgdir/usr/share/dbus-1/services"
  install -Dm644 data/bowu-portal.service -t "$pkgdir/usr/lib/systemd/user"
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname"
  local size
  for size in 16 24 32 48 64 128 256 512; do
    install -Dm644 "data/icons/$size.png" "$pkgdir/usr/share/icons/hicolor/${size}x$size/apps/bowu.png"
  done
}
