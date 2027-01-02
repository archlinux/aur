# Maintainer: TheElevatedOne <adam.mlady@elevated.red>

pkgname=audio-tagger-bin
_pkgname=audio-tagger
pkgver=0.1.0
pkgrel=2
pkgdesc='Tag editor for audio files in the style of Mp3tag, with a command line tool (prebuilt)'
arch=('x86_64')
url='https://github.com/TheElevatedOne/audio-tagger'
license=('GPL-3.0-or-later')
depends=('cairo' 'curl' 'gdk-pixbuf2' 'glib2' 'glibc' 'gtk3' 'hicolor-icon-theme' 'libgcc' 'libstdc++' 'pango' 'taglib' 'zlib')
optdepends=('rsgain: ReplayGain')
provides=("$_pkgname=$pkgver")
conflicts=("$_pkgname")
# The release binaries are built on Arch Linux by the GitHub workflow and already stripped.
options=('!debug' '!strip')
# Release tags have no "v" prefix.
source_x86_64=("$url/releases/download/$pkgver/$_pkgname-$pkgver-linux-x86_64.tar.gz")
sha256sums_x86_64=('9e5e459ce49ad11a32f34b32b7f27c303a918d04fe8176903ea1bd32e56e112a')

package() {
  cd "$_pkgname-$pkgver-linux-$CARCH"
  install -Dm755 bin/audio-tagger bin/atagctl -t "$pkgdir/usr/bin"
  find share -type f -exec install -Dm644 {} "$pkgdir/usr/{}" \;
  install -Dm644 README.md CHANGELOG.md -t "$pkgdir/usr/share/doc/$_pkgname"
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname"
}
