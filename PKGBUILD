# Maintainer: Simon Weiss <wonder ( at) simonweiss (dot )space>

pkgname=flac-verifier-bin
_pkgname=flac-verifier

pkgver=4.3.2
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
sha256sums=('45a6a9e8c3a79eb8a4b51b0192dbfa693b439bee7229dac1b10ff09e5b4e72d9'
  '547d79c159bc07f6294b5df65395377a91ca48e339b7f8696d4936743ed92911')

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
