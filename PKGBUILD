# Maintainer: asafelobotomy
# uQ's own wallpaper collection: CC0 photos and paintings, sized for screens up to 4K, with
# folders for time of day, seasons and themes that work as slideshows. Built by
# scripts/build-wallpaper-pack.sh from pictures.json and published as a release asset of the uq
# repo (tag wallpapers-X.Y.Z, made by .github/workflows/wallpapers.yml); bump pkgver, then take
# the checksum from that workflow.
pkgname=uq-wallpapers
pkgver=1.1.0
pkgrel=1
pkgdesc="uQ's wallpaper collection: CC0 photos and paintings with time-of-day and season slideshows"
arch=(any)
url="https://github.com/asafelobotomy/uq"
license=(CC0-1.0)
source=("https://github.com/asafelobotomy/uq/releases/download/wallpapers-$pkgver/uq-wallpapers-$pkgver.tar")
sha256sums=('82b7d91d84c045e002faf09d6f2a25e0ea2ccdb4759e2925fb9d90ecfdbf9bd2')

package() {
  local dest="$pkgdir/usr/share/uq/wallpapers"
  install -d "$dest"
  cp -a --no-preserve=ownership "$srcdir/uq-wallpapers-$pkgver/." "$dest/"
  find "$dest" -type d -exec chmod 755 {} +
  find "$dest" -type f -exec chmod 644 {} +
  install -d "$pkgdir/usr/share/licenses/$pkgname"
  ln -s /usr/share/uq/wallpapers/CREDITS.md "$pkgdir/usr/share/licenses/$pkgname/CREDITS.md"
}
