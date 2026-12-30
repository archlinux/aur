# Maintainer: SHORiN-KiWATA <fcl709@outlook.com>
_pkgname=bowu
pkgname=bowu-git
pkgver=0.1.1.r151.gac92129
pkgrel=1
pkgdesc='Fast, Thunar-like file manager that follows your GTK theme'
arch=('x86_64')
url='https://github.com/Shorin-Linux/bowu'
license=('MIT')
depends=('glibc' 'wayland' 'fontconfig' 'freetype2' 'harfbuzz' 'libxkbcommon' 'librsvg' 'cairo' 'gdk-pixbuf2'
         'glib2' 'hicolor-icon-theme' 'adwaita-icon-theme' 'util-linux' 'coreutils' '7zip' 'libarchive'
         'xdg-desktop-portal' 'systemd-libs' 'xdg-terminal-exec' 'polkit' 'udisks2' 'gvfs' 'gvfs-smb' 'gvfs-mtp'
         'ffmpeg' 'ffmpegthumbnailer' 'mpv' 'poppler-glib' 'imagemagick' 'libheif' 'libjxl' 'libgsf' 'icoextract' 'python-pillow')
makedepends=('cargo' 'git' 'lld')
optdepends=('vulkan-driver: draw with the GPU'
            'realesrgan-ncnn-vulkan: enlarge pictures')
provides=("$_pkgname=$pkgver")
conflicts=("$_pkgname")
source=("$_pkgname::git+$url.git")
sha256sums=('SKIP')
options=('!debug' '!lto')

pkgver() {
  cd "$_pkgname"
  printf '%s.r%s.g%s' "$(sed -n 's/^version = "\(.*\)"/\1/p' Cargo.toml)" "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

prepare() {
  cd "$_pkgname"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$CARCH-unknown-linux-gnu"
}

build() {
  cd "$_pkgname"
  export RUSTUP_TOOLCHAIN=stable CARGO_TARGET_DIR=target BOWU_VERSION="$pkgver"
  export RUSTFLAGS="-Clink-arg=-fuse-ld=lld -Clink-arg=-Wl,-z,relro,-z,now,-z,pack-relative-relocs,--icf=all"
  cargo build --frozen --release --target "$CARCH-unknown-linux-gnu"
}

package() {
  cd "$_pkgname"
  install -Dm755 "target/$CARCH-unknown-linux-gnu/release/bowu" -t "$pkgdir/usr/bin"
  install -Dm644 data/bowu.desktop data/bowu-chooser.desktop -t "$pkgdir/usr/share/applications"
  install -Dm644 data/bowu.portal -t "$pkgdir/usr/share/xdg-desktop-portal/portals"
  install -Dm644 data/org.freedesktop.impl.portal.desktop.bowu.service -t "$pkgdir/usr/share/dbus-1/services"
  install -Dm644 data/bowu-portal.service -t "$pkgdir/usr/lib/systemd/user"
  install -Dm644 data/design.conf -t "$pkgdir/usr/share/doc/$pkgname"
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname"
  local size
  for size in 16 24 32 48 64 128 256 512; do
    install -Dm644 "data/icons/$size.png" "$pkgdir/usr/share/icons/hicolor/${size}x$size/apps/bowu.png"
  done
}
