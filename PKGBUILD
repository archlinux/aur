# Maintainer: tiziodcaio <dbas.so@poul.org>
# Contributor: tassiovirginio <tassiovirginio@gmail.com>

pkgname=strata-bin
pkgver=1.4.0
pkgrel=1
pkgdesc='A fast, keyboard-first file manager for Linux'
arch=('x86_64' 'aarch64')
url='https://stratafiles.io/'
license=('MIT')
provides=('strata-files')
conflicts=('strata-files')
depends=(
    "bubblewrap"
    "cairo"
    "fontconfig"
    "gdk-pixbuf2"
    "glib2"
    "gvfs"
    "libxkbcommon"
    "pango"
    "poppler-glib"
    "wayland"
    "xdg-utils"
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
source_x86_64=(
  "https://github.com/lgse/strata/releases/download/v${pkgver}/strata-${pkgver}-x86_64-unknown-linux-gnu.tar.gz"
)
sha256sums_x86_64=('390aca62c9b78b02e0a004da4143154c802f7c0622a4779004c60fd969cd2ea2')
sha256sums_aarch64=('30d6fa804c38a35441f4bdbeae885e1a18984496152d682029e1f89e9caa6130')

source_aarch64=(
  "https://github.com/lgse/strata/releases/download/v${pkgver}/strata-${pkgver}-aarch64-unknown-linux-gnu.tar.gz"
)


package() {
  local _dir="strata-${pkgver}-${CARCH}-unknown-linux-gnu"

  cd "$srcdir/$_dir"

  install -Dm755 strata "$pkgdir/usr/bin/strata"
  install -Dm644 io.github.lgse.Strata.desktop "$pkgdir/usr/share/applications/io.github.lgse.Strata.desktop"
  install -Dm644 io.github.lgse.Strata.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/io.github.lgse.Strata.svg"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 THIRD_PARTY_LICENSES.md "$pkgdir/usr/share/licenses/$pkgname/THIRD_PARTY_LICENSES.md"
  install -Dm644 UnRAR.txt "$pkgdir/usr/share/licenses/$pkgname/UnRAR.txt"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
  install -Dm644 docs/portal-file-chooser.md "$pkgdir/usr/share/doc/$pkgname/portal-file-chooser.md"
  install -Dm644 io.github.lgse.Strata.FileManager1.service "$pkgdir/usr/share/dbus-1/services/io.github.lgse.Strata.FileManager1.service"
}
