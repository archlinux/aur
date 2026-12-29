# Maintainer: satodu <sato.du@gmail.com>
pkgname=kappa-file-manager
pkgver=1.5.0
pkgrel=1
pkgdesc='Brutalist file manager for Ryoku OS and any Wayland desktop (Rust core, Quickshell UI); independent community project'
arch=('x86_64' 'aarch64')
url='https://github.com/satodu/kappa-file-manager'
license=('0BSD')
depends=('quickshell' 'ttf-nerd-fonts-symbols' 'xdg-utils' 'glib2' 'udisks2' 'gcc-libs' 'glibc' 'libmtp')
makedepends=('cargo')
optdepends=('ryoku-desktop: follow the Ryoku theme, radius and language'
            'ttf-space-grotesk: interface font'
            'ttf-fraunces-variable: title font'
            'noto-fonts-cjk: kanji watermark'
            'kdeconnect: phone pairing, ping, ring and sharing'
            'kio-fuse: browse phone folders as local files'
            'sshfs: browse SSH (SFTP) servers as local folders'
            'poppler: PDF page in the quick preview and PDF thumbnails'
            'qt6-multimedia: play audio in the quick preview'
            'rclone: browse Google Drive and OneDrive remotes (mount)'
            'matugen: Kappa-only color schemes (Appearance)'
            'swww: set an image as wallpaper from the details panel'
            'ghostty: default terminal for "Open terminal here" (any terminal in $TERMINAL also works)'
            'xdg-desktop-portal: use Kappa as the file chooser for other apps (opt-in via --set-portal)'
            'ffmpeg: video thumbnails in the grid')
_tag="v${pkgver//_/-}"
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/$_tag.tar.gz")
sha256sums=('2ea955e8a1e32635f252648fe0fe1e7c77a26cc72fcdcbac28e9a52c3cf1f967')

prepare() {
  cd "$pkgname-${pkgver//_/-}"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "$pkgname-${pkgver//_/-}"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  export RUSTFLAGS="${RUSTFLAGS:-} --remap-path-prefix=$srcdir=/build"
  cargo build --frozen --release
}

check() {
  cd "$pkgname-${pkgver//_/-}"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo test --frozen --release
}

package() {
  cd "$pkgname-${pkgver//_/-}"

  # Rust backend (not on PATH: the launcher points the interface at it)
  install -Dm755 "target/release/$pkgname" "$pkgdir/usr/lib/$pkgname/$pkgname"

  # QML interface
  install -d "$pkgdir/usr/share/$pkgname/qml"
  cp -r qml/. "$pkgdir/usr/share/$pkgname/qml/"
  find "$pkgdir/usr/share/$pkgname/qml" -type d -exec chmod 755 {} +
  find "$pkgdir/usr/share/$pkgname/qml" -type f -exec chmod 644 {} +

  # Launcher, desktop entry, icon and license
  install -Dm755 "packaging/$pkgname" "$pkgdir/usr/bin/$pkgname"
  install -Dm644 "packaging/$pkgname.desktop" "$pkgdir/usr/share/applications/$pkgname.desktop"
  install -Dm644 "packaging/$pkgname.svg" "$pkgdir/usr/share/icons/hicolor/scalable/apps/$pkgname.svg"
  install -Dm644 assets/logo.png "$pkgdir/usr/share/icons/hicolor/256x256/apps/$pkgname.png"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"

  # Portal FileChooser (opt-in: só vira padrão com --set-portal, nunca substitui o portal existente)
  install -Dm644 "packaging/kappa.portal" "$pkgdir/usr/share/xdg-desktop-portal/portals/kappa.portal"
  install -Dm644 "packaging/org.freedesktop.impl.portal.desktop.kappa.service" "$pkgdir/usr/share/dbus-1/services/org.freedesktop.impl.portal.desktop.kappa.service"
}
