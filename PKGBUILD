# Maintainer: TheElevatedOne <adam.mlady@elevated.ovh>

pkgname=hypr-recover-bin
_pkgname=hypr-recover
pkgver=0.1.0
pkgrel=1
pkgdesc='Recover Hyprland from safe mode after a crash and restart crashed apps (prebuilt)'
arch=('x86_64')
url='https://github.com/TheElevatedOne/hypr-recover'
license=('GPL-3.0-or-later')
depends=(
  'glibc'
  'hyprland'
  'libgcc'
)
optdepends=(
  'libnotify: desktop notification when something could not be recovered'
  'uwsm: start apps in systemd units of their own'
)
provides=("$_pkgname=$pkgver")
conflicts=("$_pkgname")
# Built and stripped on Arch Linux by the upstream release workflow. Tags have no "v".
options=('!debug' '!strip')
source=("$_pkgname-$pkgver-linux-x86_64.tar.gz::$url/releases/download/$pkgver/$_pkgname-$pkgver-linux-x86_64.tar.gz")
sha256sums=('6e26e27845b7251c461ce9b65588a12ea39533260b2080e254b6dd797caa7815')

package() {
  cd "$_pkgname-$pkgver-linux-$CARCH"
  install -d "$pkgdir/usr"
  cp -a bin lib share "$pkgdir/usr/"
  install -Dm644 README.md CHANGELOG.md -t "$pkgdir/usr/share/doc/$_pkgname"
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname"
}
