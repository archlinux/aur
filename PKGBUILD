# Maintainer: MeIsGaming <info@meisgaming.net>
# Contributor: FaeArtz <239072306+FaeArtz@users.noreply.github.com>

pkgname=refind-theme-neon
_name=neon-theme
pkgver=1.0
pkgrel=1
pkgdesc="Retro neon theme for rEFInd and Plymouth, drawn for your screen from your own wallpaper"
arch=('any')
url="https://github.com/FaeArtz/neon-theme"
license=('MIT' 'OFL-1.1')
depends=('bash' 'python' 'python-pillow')
optdepends=('refind: boot menu theme'
            'plymouth: boot splash')
install=$pkgname.install
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('7962b3d3f5ae6b58b004b43ef8fdb2f454a41db76ae9fb54f0b2630f55ebd7a9')

package() {
  cd "$_name-$pkgver"
  local _dir="$pkgdir/usr/share/$_name"

  # install.sh draws the theme with src/gen.py and copies it to the ESP
  install -d "$_dir"
  cp -r --no-preserve=ownership src "$_dir/"
  install -Dm755 -t "$_dir" install.sh

  install -Dm644 -t "$pkgdir/usr/share/doc/$pkgname" README.md
  install -Dm644 -t "$pkgdir/usr/share/licenses/$pkgname" LICENSE src/fonts/OFL-*.txt src/ronbm/LICENSE-RONBM
}
