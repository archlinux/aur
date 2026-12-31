# Maintainer: Nguyen Hoang Ky <nhktmdzhg at gmail dot com>
pkgname=maple-mono-nf-cn-unhinted
pkgver=8.0
pkgrel=1
pkgdesc="Open source monospace font with round corner, ligatures and Nerd-Font icons for IDE and terminal, fine-grained customization options."
arch=('any')
url="https://github.com/subframe7536/maple-font"
license=('OFL 1.1')
source=("https://github.com/subframe7536/maple-font/releases/download/v$pkgver/MapleMono-NF-CN-unhinted.zip")
sha256sums=('c96e84e50c552ab5e3db7b44c94f772aa63e636d44b7a07f3e3311fd8396485b')

package() {
    install -d "$pkgdir/usr/share/fonts/maple-mono-nf-cn-unhinted"
    cp -r $srcdir/*.ttf $pkgdir/usr/share/fonts/maple-mono-nf-cn-unhinted/
}
