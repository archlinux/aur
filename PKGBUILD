# Maintainer: hahwul <hahwul@gmail.com>
pkgname=ruto
pkgver=0.2.0
pkgrel=1
pkgdesc='Run tasks with the first available implementation'
arch=('x86_64' 'aarch64')
url='https://github.com/hahwul/ruto'
license=('MIT')
depends=('sh')
source_x86_64=("$url/releases/download/v$pkgver/ruto-v$pkgver-linux-x86_64.tar.gz")
source_aarch64=("$url/releases/download/v$pkgver/ruto-v$pkgver-linux-arm64.tar.gz")
sha256sums_x86_64=('2062b755bdb77269c4aee8690ac8d3f5a0546b4d1855313bf97312429d2cb494')
sha256sums_aarch64=('12ac285a7f1d0ddbf72690d5e46032bbb41555b986378f6d44f1c7914c8e168f')

package() {
  local cpu="$CARCH"
  [[ "$cpu" != aarch64 ]] || cpu=arm64
  cd "$srcdir/ruto-v$pkgver-linux-$cpu" || return 1
  install -Dm755 ruto "$pkgdir/usr/bin/ruto"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/ruto/LICENSE"
  install -Dm644 ruto.1 "$pkgdir/usr/share/man/man1/ruto.1"
  install -Dm644 completions/ruto.bash "$pkgdir/usr/share/bash-completion/completions/ruto"
  install -Dm644 completions/_ruto "$pkgdir/usr/share/zsh/site-functions/_ruto"
  install -Dm644 completions/ruto.fish "$pkgdir/usr/share/fish/vendor_completions.d/ruto.fish"
}
