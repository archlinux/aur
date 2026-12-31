pkgname=maple-mono-nf-cn
pkgver=8.0
pkgrel=1
pkgdesc="Maple Mono font with Nerd Fonts symbols and Chinese support"
arch=('any')
url="https://github.com/subframe7536/maple-mono-nf"
license=('OFL')
groups=('fonts')

source=("https://github.com/subframe7536/maple-font/releases/download/v$pkgver/MapleMono-NF-CN-unhinted.zip")
sha256sums=('c96e84e50c552ab5e3db7b44c94f772aa63e636d44b7a07f3e3311fd8396485b')
package() {
  # Create the font directory if it doesn't exist
  install -d "$pkgdir/usr/share/fonts/maple-mono-nf-cn"

  # Install the font files
#   cp -r "$srcdir/*otf" "$pkgdir/usr/share/fonts/maple-mono-nf-cn/"
  cp -r $srcdir/*.ttf $pkgdir/usr/share/fonts/maple-mono-nf-cn/
}
