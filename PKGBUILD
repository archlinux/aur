# Maintainer: Matt Quintanilla <matt @ matt quintanilla . xyz>
# Contributor: Yurenev Nikolay <yurnik2004 at gmail.com>

pkgname='zvm'
pkgver='0.9.7'
pkgrel='1'
pkgdesc='Version manager for Zig compilers'
arch=('x86_64' 'armv7h')
url='https://github.com/tristanisham/zvm'
license=('MIT')
makedepends=('go')
source=(
    "$pkgname-$pkgver.tar.gz::https://github.com/tristanisham/zvm/archive/refs/tags/v$pkgver.tar.gz"
)

md5sums=('d8b56f932a4503421711bc7244288cd8')

build() {
    cd $pkgname-$pkgver
    go build
}

package() {
    cd $pkgname-$pkgver
    install -Dm755 "${pkgname}" -t "${pkgdir}/usr/bin/"
    install -d "${pkgdir}/usr/share/bash-completion/completions" \
             "${pkgdir}/usr/share/zsh/site-functions" \
             "${pkgdir}/usr/share/fish/vendor_completions.d"

  "${pkgdir}/usr/bin/zvm" completion bash > "${pkgdir}/usr/share/bash-completion/completions/zvm"
  "${pkgdir}/usr/bin/zvm" completion zsh > "${pkgdir}/usr/share/zsh/site-functions/_zvm"
  "${pkgdir}/usr/bin/zvm" completion fish > "${pkgdir}/usr/share/fish/vendor_completions.d/zvm.fish"
}
