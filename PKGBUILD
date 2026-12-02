# Maintainer: wiperr <shivang.rath@gmail.com>
pkgname=pairfree-bin
_pkgname=PairFree
pkgver=0.23.0
pkgrel=1
pkgdesc="Control settings of wireless earbuds and headphones (noise control, equalizer, touch controls) from many brands"
arch=('x86_64')
url="https://github.com/Omega-Destroyer/PairFree"
license=('GPL-3.0-only')
depends=('bluez' 'bluez-libs' 'cairo' 'glib2' 'gtk4')
optdepends=('libpulse: pactl, required for the hearing and seal tests, and paplay for test tones'
            'pipewire: pw-play for test tones'
            'alsa-utils: aplay for test tones'
            'zenity: import and export equalizer profiles (GTK)'
            'kdialog: import and export equalizer profiles (KDE)')
provides=('pairfree')
conflicts=('pairfree')
# Prebuilt Kotlin/Native binary; stripping is unnecessary and risky.
options=('!strip' '!debug')
source=("$pkgname-$pkgver.tar.gz::$url/releases/download/v$pkgver/$_pkgname-$pkgver-linux-x86_64.tar.gz")
sha256sums=('575da0ed37782962fe5ee8ce4046719c3e63536e14eaa01ed561a6b1aa139f52')

package() {
  cd "$_pkgname-$pkgver"
  install -Dm755 "$_pkgname" "$pkgdir/usr/bin/$_pkgname"
  install -Dm644 pairfree.desktop "$pkgdir/usr/share/applications/pairfree.desktop"
  install -Dm644 pairfree.png "$pkgdir/usr/share/icons/hicolor/256x256/apps/pairfree.png"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.txt "$pkgdir/usr/share/doc/$pkgname/README.txt"
}
