# Maintainer: spectroman <spectroman at spectronet dot org>
#
# The Kodi Remote Plasma widget from the public repository at the release
# tag. The copy on the AUR pins the checksum (packaging/aur/release.sh);
# this one in the repository cannot, as the tree it hashes includes it.

pkgname=plasma6-applets-kodi-remote
pkgver=1.1.0
pkgrel=1
pkgdesc="Plasma 6 widget to remote-control Kodi: playback, navigation pad, subtitles and audio, movie and episode details with cast, season and episode browser"
arch=('any')
url="https://git.spectronet.org/public-access/kodi-plasma-widget"
license=('GPL-2.0-or-later')
depends=('plasma-workspace')
makedepends=('git')
checkdepends=('nodejs')
source=("git+https://git.spectronet.org/public-access/kodi-plasma-widget.git#tag=v${pkgver}")
sha256sums=('af3d9ebcf6ae93887293d42d899de5dac4b5108a2b2b50a203ad6873c9afe528')

check() {
  cd kodi-plasma-widget
  node --test tests/
}

package() {
  cd kodi-plasma-widget
  local dest="$pkgdir/usr/share/plasma/plasmoids/org.spectronet.kodiremote"
  install -d "$dest"
  cp -r --no-preserve=ownership plasmoid/. "$dest/"
  find "$dest" -type d -exec chmod 755 {} + -o -type f -exec chmod 644 {} +
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
