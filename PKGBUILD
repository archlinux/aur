# Maintainer: someoneonsmile <someoneonsmile@gmail.com>
pkgname=clip-cli-nightly-bin
conflicts=('clip' 'clip-bin' 'clip-cli-bin')
provides=('clip')
pkgver=3.1.0+nightly+20261218+0+gc5424e67
pkgrel=1
pkgdesc="System clipboard bridge for the terminal — nightly build (pipe content in, paste content out)"
arch=('x86_64' 'aarch64')
url="https://github.com/someoneonsmile/clip"
license=('MIT')
options=('!strip' '!debug')

_source_base="${url}/releases/download/nightly"

# 同 aur/PKGBUILD：nightly 资产同样是滚动覆盖且文件名不含版本号，
# 本地文件名带上 pkgver（含日期+提交数+sha）可避免复用旧缓存。
source_x86_64=("clip-${pkgver}-x86_64-linux-gnu.tar.gz::${_source_base}/clip-x86_64-linux-gnu.tar.gz")
source_aarch64=("clip-${pkgver}-aarch64-linux-gnu.tar.gz::${_source_base}/clip-aarch64-linux-gnu.tar.gz")
sha256sums_x86_64=('SKIP')
sha256sums_aarch64=('SKIP')

package() {
    cd "$srcdir"
    tar xzf "clip-${pkgver}-${CARCH}-linux-gnu.tar.gz"
    install -Dm755 "clip-${CARCH}-linux-gnu/clip" "$pkgdir/usr/bin/clip"
    install -Dm644 "clip-${CARCH}-linux-gnu/complete/clip.bash" "$pkgdir/usr/share/bash-completion/completions/clip"
    install -Dm644 "clip-${CARCH}-linux-gnu/complete/_clip" "$pkgdir/usr/share/zsh/site-functions/_clip"
    install -Dm644 "clip-${CARCH}-linux-gnu/complete/clip.fish" "$pkgdir/usr/share/fish/vendor_completions.d/clip.fish"
    install -Dm644 "clip-${CARCH}-linux-gnu/man/clip.1" "$pkgdir/usr/share/man/man1/clip.1"
}
