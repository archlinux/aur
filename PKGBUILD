# Maintainer: Jordon de Hoog <jordon.dehoog@gmail.com>
pkgname=dfdu-bin
pkgver=0.6.3
pkgrel=1
pkgdesc="Disk usage browser for the terminal"
arch=('x86_64' 'aarch64')
url="https://github.com/jordond/dfdu"
license=('MIT')
provides=('dfdu')
conflicts=('dfdu')
options=('!debug' '!strip')
source_x86_64=("$pkgname-$pkgver-x86_64.tar.xz::$url/releases/download/v$pkgver/dfdu-x86_64-unknown-linux-musl.tar.xz")
source_aarch64=("$pkgname-$pkgver-aarch64.tar.xz::$url/releases/download/v$pkgver/dfdu-aarch64-unknown-linux-musl.tar.xz")
sha256sums_x86_64=('5b9b083d3bb110e6ad522e32c275803f8ce077f948eb828a7c67481893e2756d')
sha256sums_aarch64=('c717898709b22750a3296abc43f383360e22cda4eff61d6762874414bfea3091')

package() {
    cd "dfdu-$CARCH-unknown-linux-musl"
    install -Dm755 dfdu "$pkgdir/usr/bin/dfdu"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm644 man/*.1 -t "$pkgdir/usr/share/man/man1"
    install -Dm644 completions/dfdu.bash "$pkgdir/usr/share/bash-completion/completions/dfdu"
    install -Dm644 completions/_dfdu "$pkgdir/usr/share/zsh/site-functions/_dfdu"
    install -Dm644 completions/dfdu.fish "$pkgdir/usr/share/fish/vendor_completions.d/dfdu.fish"
}
