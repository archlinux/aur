# Maintainer: Small Hours Games
# AUR package for the smallhours developer CLI (installs the `smallhours` command).
# Release: tag the platform repo `cli-v<version>` (matching cli/package.json), push the tag,
# bump pkgver here, then `updpkgsums && makepkg --printsrcinfo > .SRCINFO` in the AUR clone.
pkgname=smallhours-dev
pkgver=0.1.0
pkgrel=1
pkgdesc="smallhours: developer CLI for Small Hours Games (dev.smallhours.se)"
arch=('any')
url="https://github.com/small-hours-games/smallhours/tree/main/cli"
license=('MIT')
depends=('nodejs>=22')
optdepends=('qrencode: QR code for the phone link in smallhours play')
source=("$pkgname-$pkgver.tar.gz::https://github.com/small-hours-games/smallhours/archive/refs/tags/cli-v$pkgver.tar.gz")
sha256sums=('1f76672f3b79a5e3d6917d8569ad4092b82df6b3ffe26c3e2959d72c0ed13fc7')

package() {
  cd "smallhours-cli-v$pkgver/cli"
  install -d "$pkgdir/usr/lib/$pkgname"
  cp -r bin src package.json "$pkgdir/usr/lib/$pkgname/"
  chmod 755 "$pkgdir/usr/lib/$pkgname/bin/smallhours.js"
  install -d "$pkgdir/usr/bin"
  ln -s "/usr/lib/$pkgname/bin/smallhours.js" "$pkgdir/usr/bin/smallhours"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
