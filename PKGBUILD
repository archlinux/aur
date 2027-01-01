# Maintainer: hahwul <hahwul@gmail.com>
pkgname=ruto
pkgver=0.1.0
pkgrel=1
pkgdesc='Run tasks with the first available implementation'
arch=('x86_64' 'aarch64')
url='https://github.com/hahwul/ruto'
license=('MIT')
depends=('sh')
source_x86_64=("$url/releases/download/v$pkgver/ruto-v$pkgver-linux-x86_64.tar.gz")
source_aarch64=("$url/releases/download/v$pkgver/ruto-v$pkgver-linux-arm64.tar.gz")
sha256sums_x86_64=('29b25ee44c68caf9a393e62aaf9941cbca270d1d063b55b37efa4e6f85aa9e11')
sha256sums_aarch64=('b2d9cfc23d66e27246aae64c098071dd75f99a4d151743e2114ccf8210745ec4')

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
