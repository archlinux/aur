# Maintainer: Allie Bayless <drbayless@gmail.com>
#
# Generated from packaging/aur/PKGBUILD.in by packaging/aur/render-pkgbuild.sh.
# Edit the template in the rigwatch repository, not this file.

pkgname=rigwatch-bin
pkgver=0.0.23
pkgrel=1
pkgdesc="Live terminal dashboard for CPU, GPU, RAM and disk on your servers, over SSH"
arch=('x86_64' 'aarch64')
url="https://github.com/allisonhere/rigwatch"
license=('MIT')
provides=("rigwatch=$pkgver")
conflicts=('rigwatch' 'rigwatch-git')
# Upstream ships a static, already-stripped binary; re-stripping it only
# produces an empty debug package.
options=('!strip' '!debug')

source=("LICENSE-$pkgver::$url/raw/v$pkgver/LICENSE")
source_x86_64=("$pkgname-$pkgver-x86_64.tar.gz::$url/releases/download/v$pkgver/rigwatch-linux-x86_64.tar.gz")
source_aarch64=("$pkgname-$pkgver-aarch64.tar.gz::$url/releases/download/v$pkgver/rigwatch-linux-aarch64.tar.gz")
sha256sums=('562ddc22d91b96be9f67019b365a7f1e705a305c1749660f92b5502d75f72c2b')
sha256sums_x86_64=('74f0f5619dcf53f6c1b6c144d9c65ba287a1fbe129eea7c6e9d95e565517f471')
sha256sums_aarch64=('f144b176264391855596f24eaaab0eb28d9126dfc66dec2c35112bf9683e5978')

package() {
  install -Dm755 "$srcdir/rigwatch-linux-$CARCH" "$pkgdir/usr/bin/rigwatch"
  install -Dm644 "$srcdir/LICENSE-$pkgver" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
