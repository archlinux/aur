# Maintainer: Small Hours Games
# AUR package for the smallhours developer CLI (installs the `smallhours` command).
# Template: the "CLI release" workflow (.github/workflows/cli-release.yml) fills in pkgver and
# sha256sums for each cli-v<version> tag and pushes the result to the AUR. Releasing is only:
# bump cli/package.json, tag cli-v<version>, push the tag.
pkgname=smallhours-dev
pkgver=0.3.0
pkgrel=1
pkgdesc="smallhours: developer CLI for Small Hours Games (dev.smallhours.se)"
arch=('any')
url="https://github.com/small-hours-games/smallhours/tree/main/cli"
license=('MIT')
depends=('nodejs>=22')
optdepends=('qrencode: QR code for the phone link in smallhours play')
source=("https://github.com/small-hours-games/smallhours/releases/download/cli-v$pkgver/smallhours-cli-$pkgver.tar.gz")
sha256sums=('2bd7e593b2dd0913770c014709b766d53ede20d8786291d6e8e6439f35b6f6f8')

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
