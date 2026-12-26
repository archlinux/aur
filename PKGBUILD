# Maintainer: MeIsGaming <info@meisgaming.net>
# Contributor: FaeArtz <239072306+FaeArtz@users.noreply.github.com>

pkgname=purrr-boot
pkgver=1.3
pkgrel=1
pkgdesc="Minimal cat theme for rEFInd and Plymouth: line drawn kitties, a cushion selector and a cat napping in the corner"
arch=('any')
url="https://github.com/FaeArtz/purrr-boot"
license=('MIT' 'OFL-1.1')
depends=('bash')
optdepends=('refind: boot menu theme'
            'plymouth: boot animation'
            'python-pillow: draw the theme for your screen size and hostname')
install=$pkgname.install
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('51702c38dd6041e56e9153611785f06fb0b7cf3745b11dea093dacaea9785448')

package() {
  cd "$pkgname-$pkgver"
  local _dir="$pkgdir/usr/share/$pkgname"

  # same layout as the .deb and .rpm from upstream; install.sh copies from here
  install -d "$_dir"
  cp -r --no-preserve=ownership build palettes src "$_dir/"
  install -Dm755 -t "$_dir" install.sh

  install -Dm644 -t "$pkgdir/usr/share/doc/$pkgname" README.md
  install -Dm644 -t "$pkgdir/usr/share/licenses/$pkgname" LICENSE src/fonts/OFL-*.txt
}
