# Maintainer: Prabir Shrestha <mail@prabir.me>
pkgname=rblog-bin
pkgver=0.306.0
pkgrel=1
pkgdesc="Blog app"
url="https://github.com/prabirshrestha/rblog"
license=("MIT")
arch=("x86_64")
provides=("rblog-bin")
conflicts=("rblog")
source=("https://github.com/prabirshrestha/rblog/releases/download/v0.306.0/rblog-v0.306.0-x86_64-unknown-linux-musl.tar.gz")
sha256sums=("a81a9aab07c658d057064ac18be1fa1530d4db31c2d7c0a07c2ed59504b3366f")

package() {
    install -Dm755 "rblog-v0.306.0-x86_64-unknown-linux-musl/rblog" "$pkgdir/usr/bin/rblog"
}
