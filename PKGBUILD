# Maintainer: n0yd <deehark87 at gmail dot com>
pkgname=crazy-diamond-bin
pkgver=1.4.0
pkgrel=1
pkgdesc='Native download manager with segmented downloads, video, torrents and queues (a Slint/Qt fork of Prism, no web view)'
arch=('x86_64')
url='https://github.com/sxdot/crazy-diamond'
license=('MIT' 'OFL-1.1' 'LicenseRef-Ubuntu-Font' 'LicenseRef-UnRAR')
depends=('glibc' 'gcc-libs' 'qt6-base' 'dbus' 'fontconfig' 'openssl-3' 'hicolor-icon-theme')
optdepends=('ffmpeg: video downloads and media tools (otherwise downloaded on first use)'
            'yt-dlp: video downloads (otherwise downloaded on first use)'
            'xdg-desktop-portal: file and folder pickers'
            'xdg-utils: open download folders'
            'clamav: scan finished downloads')
provides=("crazy-diamond=$pkgver")
conflicts=('crazy-diamond')
options=('!strip' '!debug')
source=("$url/releases/download/v$pkgver/crazy-diamond-$pkgver-linux-x86_64.tar.gz")
sha256sums=('a9ae6b59bd870c051e452d8e366cf292a90bef5a8b80fed9be4b3df6d25a7cf8')

package() {
  cd "$srcdir/crazy-diamond-$pkgver-linux-x86_64"

  # The app looks for the browser bridge next to its own binary. Both live in /usr/lib so the
  # bridge doesn't clash with upstream Prism's.
  install -Dm755 crazy-diamond prism-native-host -t "$pkgdir/usr/lib/crazy-diamond"
  install -d "$pkgdir/usr/bin"
  ln -s ../lib/crazy-diamond/crazy-diamond "$pkgdir/usr/bin/crazy-diamond"

  install -Dm644 crazy-diamond.desktop -t "$pkgdir/usr/share/applications"
  install -Dm644 crazy-diamond.svg -t "$pkgdir/usr/share/icons/hicolor/scalable/apps"
  install -Dm644 README.md -t "$pkgdir/usr/share/doc/$pkgname"
  install -Dm644 LICENSE licenses/*.txt -t "$pkgdir/usr/share/licenses/$pkgname"
}
