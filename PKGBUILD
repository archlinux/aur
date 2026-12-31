# Maintainer: GeiserX <9169332+GeiserX@users.noreply.github.com>
pkgname=threadgrep-bin
pkgver=0.3.0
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
sha256sums_x86_64=('f2df016d7749424202f0044ac26f90694e3d469b09c7cf6dc0ef48717fc5d911')
sha256sums_aarch64=('9fb06a3d88001ef6ac14b113908fadface4cae27b0f20086c939f8aecf10efb7')
package() {
  install -Dm755 "threadgrep-v$pkgver-$CARCH-unknown-linux-gnu/threadgrep" "$pkgdir/usr/bin/threadgrep"
}
