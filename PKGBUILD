# Maintainer: Small Hours Games
# AUR package for the smallhours developer CLI (installs the `smallhours` command).
# Release: tag the platform repo `cli-v<version>` (matching cli/package.json) and push the tag;
# the "CLI release" workflow attaches a cli/-only tarball to that release. Then bump pkgver here
# and run `updpkgsums && makepkg --printsrcinfo > .SRCINFO` in the AUR clone.
pkgname=smallhours-dev
pkgver=0.1.1
pkgrel=1
pkgdesc="smallhours: developer CLI for Small Hours Games (dev.smallhours.se)"
arch=('any')
url="https://github.com/small-hours-games/smallhours/tree/main/cli"
license=('MIT')
depends=('nodejs>=22')
optdepends=('qrencode: QR code for the phone link in smallhours play')
source=("https://github.com/small-hours-games/smallhours/releases/download/cli-v$pkgver/smallhours-cli-$pkgver.tar.gz")
sha256sums=('976d218c948273615bac87a2e39135a4dbd775e123c94efcf5db7e73ffff93d6')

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
