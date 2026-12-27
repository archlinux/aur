# Maintainer: D Basso <dbas.so@poul.org>

pkgname=strata-files-git
pkgver=v1.5.2.nightly.20261226.2.r11.g142f598
pkgrel=1
pkgdesc='A fast, keyboard-first file manager for Linux'
url='https://stratafiles.io/'
license=(MIT)
makedepends=('cargo' 'quickjs-ng')
depends=(
  'bubblewrap'
  'cairo'
  'fontconfig'
  'gdk-pixbuf2'
  'glib2'
  'gvfs'
  'libxkbcommon'
  'unrar'
  'wayland'
  'xdg-utils'
)
optdepends=(
    "alsa-lib: preview sound through ALSA"
    "ffmpeg: video previews"
    "ffmpegthumbnailer: video thumbnails"
    "gvfs-smb: SMB network locations"
    "imagemagick: RAW image previews"
    "libpulse: preview sound through PulseAudio or PipeWire"
    "libraw: RAW image previews when ImageMagick is unavailable"
    "libx11: X11 sessions"
    "libxcursor: X11 sessions"
    "libxi: X11 sessions"
    "libxkbcommon-x11: X11 sessions"
    "libxrandr: X11 sessions"
    "squashfs-tools: AppImage icon thumbnails"
    "vulkan-icd-loader: GPU rendering instead of the CPU renderer"
    "xdg-terminal-exec: preferred Open in Terminal launcher (AUR)"
)
arch=('x86_64')
source=("git+https://github.com/lgse/strata.git")
sha256sums=('SKIP')
provides=(strata-files)
conflicts=(strata-files)

pkgver() {
  cd strata
  git describe --long --abbrev=7 | sed 's/\([^-]*-g\)/r\1/;s/-/./g'
}

options=(!lto)

prepare() {
    cd strata
    : ${RUSTUP_TOOLCHAIN:=stable}
    cargo fetch --locked --target host-tuple
}

build() {
    cd strata
    export ZSTD_SYS_USE_PKG_CONFIG=1
    export CARGO_PROFILE_RELEASE_LTO=false
    : ${RUSTUP_TOOLCHAIN:=stable}
    export CARGO_TARGET_DIR=target
    cargo build --frozen --release
}

check() {
    cd strata
    export RUSTUP_TOOLCHAIN=stable
    cargo test --frozen
}

package() {
    cd strata
    install -Dm0755 -t "$pkgdir/usr/bin/" "target/release/strata"
    # for custom license, e.g. MIT
    # install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  # install -Dm755 strata "$pkgdir/usr/bin/strata"
  install -Dm644 data/io.github.lgse.Strata.desktop "$pkgdir/usr/share/applications/io.github.lgse.Strata.desktop"
  install -Dm644 data/brand/strata-logo-white.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/io.github.lgse.Strata.svg"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 THIRD_PARTY_LICENSES.md "$pkgdir/usr/share/licenses/$pkgname/THIRD_PARTY_LICENSES.md"
  install -Dm644 data/licenses/UnRAR.txt "$pkgdir/usr/share/licenses/$pkgname/UnRAR.txt"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
  install -Dm644 docs/portal-file-chooser.md "$pkgdir/usr/share/doc/$pkgname/portal-file-chooser.md"
  install -Dm644 data/io.github.lgse.Strata.FileManager1.service "$pkgdir/usr/share/dbus-1/services/io.github.lgse.Strata.FileManager1.service"
}
