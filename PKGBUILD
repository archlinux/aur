# Maintainer: BurekOne <zaludjenik at hotmail dot com>

pkgname=dungeonfray-linux
pkgver=0.8
pkgrel=2
pkgdesc="Fast-paced roguelike/puzzle game with random dungeons, turn-based combat and perma-death (game download from ModDB by hand)"
arch=('x86_64')
url="https://www.moddb.com/games/dungeon-fray"
license=('LicenseRef-dungeonfray')
depends=('lib32-glibc' 'lib32-zlib' 'lib32-alsa-lib' 'lib32-libx11' 'lib32-libxext')
optdepends=('lib32-sdl12-compat: scaled fullscreen and better behaviour on modern desktops'
            'lib32-pipewire: sound on PipeWire systems'
            'lib32-alsa-plugins: sound on PulseAudio systems')
conflicts=('dungeonfray')
replaces=('dungeonfray')
# The game is a PyInstaller one-file binary: stripping it destroys the embedded archive.
options=('!strip' '!debug')

# ModDB blocks scripted downloads and the game's license forbids mirroring it, so
# the archive has to be downloaded in a browser from
#   https://www.moddb.com/games/dungeon-fray/downloads/dungeon-fray-08-full-version-for-linux
# fetch-archive.sh picks it up from the Downloads folder (or it can be put next to
# this PKGBUILD); if it isn't found, it explains what to do.
_archive=dungeonfray0.8full-linux-only.tar.gz
_page=www.moddb.com/games/dungeon-fray/downloads/dungeon-fray-08-full-version-for-linux
DLAGENTS+=("manual::/bin/sh $startdir/fetch-archive.sh %u %o")
source=("$_archive::manual://$_page"
        'dungeonfray.sh'
        'dungeonfray.desktop')
sha256sums=('d9538703dec5baa6d34b62a1a27b1acdeb334eb18313c01b1d1683d70aeb38f8'
            'bb52bf94458d8d6d1ac2e120f53fd379a33c556a7b20cb68063265132ae07dc0'
            'c8642a5cdde5f3f20c57135e342cfd77ead32a79cf1908defd6c91acb89cf042')

package() {
  cd dungeonfray0.8full-linux-only

  install -Dm755 dungeonfray "$pkgdir/opt/dungeonfray/dungeonfray"
  cp -r --no-preserve=mode,ownership data "$pkgdir/opt/dungeonfray/"
  find "$pkgdir/opt/dungeonfray/data" -type d -exec chmod 755 {} +
  find "$pkgdir/opt/dungeonfray/data" -type f -exec chmod 644 {} +

  install -Dm755 "$srcdir/dungeonfray.sh" "$pkgdir/usr/bin/dungeonfray"
  install -Dm644 "$srcdir/dungeonfray.desktop" -t "$pkgdir/usr/share/applications/"
  install -Dm644 data/sprites/heroes.png "$pkgdir/usr/share/icons/hicolor/64x64/apps/dungeonfray.png"

  install -Dm644 README.txt changelog.txt -t "$pkgdir/usr/share/doc/$pkgname/"
  install -Dm644 license/* -t "$pkgdir/usr/share/licenses/$pkgname/"
}
