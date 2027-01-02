# Maintainer: GeiserX <9169332+GeiserX@users.noreply.github.com>
pkgname=threadgrep-bin
pkgver=0.4.0
pkgrel=1
pkgdesc="Find old AI coding-agent conversations by what was said in them"
arch=('x86_64' 'aarch64')
url="https://github.com/GeiserX/threadgrep"
license=('GPL-3.0-or-later')
depends=('glibc' 'gcc-libs')
optdepends=('openssh: search other computers')
provides=('threadgrep')
conflicts=('threadgrep')
options=('!strip' '!debug')
source_x86_64=("$url/releases/download/v$pkgver/threadgrep-v$pkgver-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("$url/releases/download/v$pkgver/threadgrep-v$pkgver-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('df0e2dd7528006fa08fbadd07915db2319f78d2fe856b6511c7bcded78c95514')
sha256sums_aarch64=('ddbf8963336fcf7c1e1ab0898e6cf94b68c8c4e1c314c2e3f02bd422c89dbac9')
package() {
  install -Dm755 "threadgrep-v$pkgver-$CARCH-unknown-linux-gnu/threadgrep" "$pkgdir/usr/bin/threadgrep"
}
