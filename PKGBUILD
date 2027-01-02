# Maintainer: darkstardevx <dev@cybercoretech.net>

pkgname=vortexwall-bin
_pkgname=vortexwall
pkgver=0.6.1
pkgrel=1
pkgdesc="Bans addresses that keep failing to log in, with nftables: watches SSH and 31 other programs, with a terminal interface (prebuilt)"
arch=('x86_64' 'aarch64')
url="https://cybercoretech.github.io/vortexwall/"
license=('MIT')
depends=('nftables' 'systemd')
optdepends=('curl: blocklists and messages about bans')
options=('!debug')
provides=('vortexwall')
conflicts=('vortexwall')
install=$pkgname.install
_base="https://github.com/cybercoretech/vortexwall"
source=("$_pkgname-$pkgver.tar.gz::$_base/archive/refs/tags/v$pkgver.tar.gz")
source_x86_64=("$_pkgname-$pkgver-x86_64.tar.gz::$_base/releases/download/v$pkgver/vortexwall-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("$_pkgname-$pkgver-aarch64.tar.gz::$_base/releases/download/v$pkgver/vortexwall-aarch64-unknown-linux-gnu.tar.gz")
sha256sums=('ce92de7ce0d71cf285d14115b61fc0a7777b93582658c6a317e3dbc02f600483')
sha256sums_x86_64=('22f6f6d7ce478431c05d641f04245be3201b0cc9b5ae96c266aefa83f5d59c71')
sha256sums_aarch64=('871fd2da718f5825c96e1abb7ab16cda5ec167b3cc8db8402e0afe677300685e')

package() {
  cd "$_pkgname-$pkgver"
  scripts/stage "$srcdir/vortexwall" "$pkgdir"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
