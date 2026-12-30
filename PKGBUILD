# Maintainer: someoneonsmile <someoneonsmile@gmail.com>
pkgname=jb-bin
provides=('jb')
conflicts=('jb')
pkgver=0.1.0
pkgrel=1
pkgdesc="极简后台任务登记簿：启动、停止、查看长驻后台命令"
arch=('x86_64' 'aarch64')
url="https://github.com/someoneonsmile/jb"
license=('MIT')
options=('!strip' '!debug')

_source_base="${url}/releases/download/v${pkgver}"

# 下载到 SRCDEST 的本地文件名带上 pkgver：
# 上游资产名不含版本号，若沿用原名，makepkg 会静默复用上一次缓存的 tar.gz，
# 导致「包版本是新的、内容却是旧的」。文件名随 pkgver 变化可强制重新下载。
source_x86_64=("jb-${pkgver}-x86_64-linux-gnu.tar.gz::${_source_base}/jb-x86_64-linux-gnu.tar.gz")
source_aarch64=("jb-${pkgver}-aarch64-linux-gnu.tar.gz::${_source_base}/jb-aarch64-linux-gnu.tar.gz")
sha256sums_x86_64=('SKIP')
sha256sums_aarch64=('SKIP')

package() {
    cd "$srcdir"
    tar xzf "jb-${pkgver}-${CARCH}-linux-gnu.tar.gz"
    install -Dm755 "jb-${CARCH}-linux-gnu/jb" "$pkgdir/usr/bin/jb"
    install -Dm644 "jb-${CARCH}-linux-gnu/complete/jb.bash" "$pkgdir/usr/share/bash-completion/completions/jb"
    install -Dm644 "jb-${CARCH}-linux-gnu/complete/_jb" "$pkgdir/usr/share/zsh/site-functions/_jb"
    install -Dm644 "jb-${CARCH}-linux-gnu/complete/jb.fish" "$pkgdir/usr/share/fish/vendor_completions.d/jb.fish"
    install -Dm644 "jb-${CARCH}-linux-gnu/man/jb.1" "$pkgdir/usr/share/man/man1/jb.1"
}
