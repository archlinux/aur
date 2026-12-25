# Maintainer: GeiserX <9169332+GeiserX@users.noreply.github.com>
pkgname=threadgrep-bin
pkgver=0.1.0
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
sha256sums_x86_64=('7e079d4c0b08807137ec6cb730b1d69a897091e03ebbda3688b112241e287d9b')
sha256sums_aarch64=('9f000c5e5325ec49be040c50bb822bbc585e7dc7ba2b7f115fbdf87d5e39925c')
package() {
  install -Dm755 "threadgrep-v$pkgver-$CARCH-unknown-linux-gnu/threadgrep" "$pkgdir/usr/bin/threadgrep"
}
