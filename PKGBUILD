# Maintainer: Simon Weiss <wonder ( at) simonweiss (dot )space>

pkgname=flac-verifier-bin
_pkgname=flac-verifier

pkgver=4.4.1
pkgrel=1

pkgdesc='Forensic FLAC authenticity verifier: detects lossy transcodes, AI upscales and fake Hi-Res (desktop app and CLI)'

arch=('x86_64')
url='https://github.com/FraysKosher/flac-verifier'
license=('AGPL-3.0-or-later')
depends=(
  'cairo'
  'dbus'
  'desktop-file-utils'
  'gdk-pixbuf2'
  'glib2'
  'glibc'
  'gstreamer'
  'gtk3'
  'hicolor-icon-theme'
  'libgcc'
  'libsoup3'
  'webkit2gtk-4.1'
)
optdepends=('xdg-utils: open files, folders and reports')
provides=("$_pkgname")
conflicts=("$_pkgname")
options=('!strip' '!debug')
source=(
  "$url/releases/download/v$pkgver/FLAC_Verifier_${pkgver}-x86_64-linux.deb"
  "$url/releases/download/v$pkgver/flac-verifier-cli-${pkgver}-x86_64-unknown-linux-gnu.tar.gz"
)
sha256sums=('50acab49b3a13d41b386f5275ab871f942b8cc0903d46716dadc17c65a0a0ffe'
  'fa428c355aca99304c965f750689f8cd07e76da4aa22d88b45554a094b1f31e0')

package() {
  # Desktop app: keep the upstream layout. Tauri finds its GStreamer plugin under /usr/lib/FLAC Verifier.
  bsdtar -xf data.tar.* -C "$pkgdir"

  desktop-file-edit \
    --set-exec='flac-verifier-desktop %f' \
    --add-mime-type=audio/flac \
    --add-mime-type=inode/directory \
    "$pkgdir/usr/share/applications/FLAC Verifier.desktop"

  install -Dm755 flac-verifier-rs "$pkgdir/usr/bin/flac-verifier-rs"
}
