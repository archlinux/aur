# Maintainer: someoneonsmile <someoneonsmile@gmail.com>
pkgname=clip-cli-bin
conflicts=('clip' 'clip-bin')
provides=('clip')
pkgver=3.0.2
pkgrel=1
pkgdesc="System clipboard bridge for the terminal - pipe content in, paste content out"
arch=('x86_64' 'aarch64')
url="https://github.com/someoneonsmile/clip"
license=('MIT')
options=('!strip' '!debug')

_source_base="${url}/releases/download/v${pkgver}"

# 下载到 SRCDEST 的本地文件名带上 pkgver：
# 上游资产名不含版本号，若沿用原名，makepkg 会静默复用上一次缓存的 tar.gz，
# 导致「包版本是新的、内容却是旧的」。文件名随 pkgver 变化可强制重新下载。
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
