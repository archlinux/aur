# Maintainer: GeiserX <9169332+GeiserX@users.noreply.github.com>
pkgname=threadgrep-bin
pkgver=0.2.0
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
sha256sums_x86_64=('713fa429a67c8ead2c9e95d8e13836b5bac3c67a4e96382b9c3ef27407590d9d')
sha256sums_aarch64=('7d29b86b721fb56aefa31f4b5050366e1c3f064e344b805cbfb57ff0f9925325')
package() {
  install -Dm755 "threadgrep-v$pkgver-$CARCH-unknown-linux-gnu/threadgrep" "$pkgdir/usr/bin/threadgrep"
}
