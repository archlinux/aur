# Maintainer: MeIsGaming <info@meisgaming.net>
# Contributor: FaeArtz <239072306+FaeArtz@users.noreply.github.com>

pkgname=refind-theme-finn-term
pkgver=1.3
pkgrel=1
pkgdesc="Terminal-style rEFInd theme in black, purple and pink, with a fake boot log and CRT scanlines"
arch=('any')
url="https://github.com/FaeArtz/refind-finn-term"
license=('MIT' 'OFL-1.1')
depends=('refind')
install=$pkgname.install
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('18528fc1559d2abb4a3f77086efaf1d9312cbdd5f1ad1af334b26a13bf03ccfd')

package() {
  cd "refind-finn-term-$pkgver"
  local _dir="$pkgdir/usr/share/refind/themes/finn-term"

  # theme files; install.sh copies them from here into the rEFInd folder on the ESP
  install -Dm644 -t "$_dir" theme.conf background.png background-windows.png \
    selection_big.png selection_small.png LICENSE-fallout-icons LICENSE-jetbrains-mono
  install -Dm644 -t "$_dir/icons" icons/*
  install -Dm644 -t "$_dir/fonts" fonts/*
  install -Dm755 -t "$_dir" install.sh

  install -Dm644 -t "$pkgdir/usr/share/doc/$pkgname" README.md
  install -Dm644 -t "$pkgdir/usr/share/licenses/$pkgname" LICENSE LICENSE-fallout-icons LICENSE-jetbrains-mono
}
