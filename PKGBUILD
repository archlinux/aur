# Maintainer: TheElevatedOne <adam.mlady@elevated.ovh>

pkgname=cc-hw-bin
_pkgname=cc-hw
pkgver=0.1.0
pkgrel=1
pkgdesc='Books RAM, CPU threads and GPU for the jobs of several Claude Code sessions on one computer (prebuilt)'
arch=('x86_64')
url='https://github.com/TheElevatedOne/claude-hw-sharing'
license=('GPL-3.0-or-later')
depends=(
  'glibc'
  'libgcc'
)
optdepends=(
  'claude-code: the program whose sessions share the computer, if not installed another way'
  'nvidia-utils: GPU and VRAM use on NVIDIA cards'
  'systemd: RAM cap and measured RAM for every job (without it jobs are only booked)'
)
provides=("$_pkgname=$pkgver")
conflicts=("$_pkgname")
# Built and stripped on Arch Linux by the upstream release workflow. Tags have no "v".
options=('!debug' '!strip')
source=("$_pkgname-$pkgver-linux-x86_64.tar.gz::$url/releases/download/$pkgver/$_pkgname-$pkgver-linux-x86_64.tar.gz")
sha256sums=('5a6ca3474cccc24ba9a5fd9738e84241ba3cd918c676aed0bbe698bc87d9de44')

package() {
  cd "$_pkgname-$pkgver-linux-$CARCH"
  install -d "$pkgdir/usr"
  cp -a bin share "$pkgdir/usr/"
  install -Dm644 README.md CHANGELOG.md -t "$pkgdir/usr/share/doc/$_pkgname"
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname"
}
