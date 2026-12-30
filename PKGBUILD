# Maintainer: lingsamuel <lingsamuelgrace at gmail dot com>
pkgname=zsh-segment-bin
pkgver=0.1.0
pkgrel=1
pkgdesc='Chinese word movement and deletion for Zsh, powered by jieba-rs'
arch=('x86_64' 'aarch64')
url='https://github.com/lingsamuel/zsh-segment'
license=('MIT')
_release="$url/releases/download/v$pkgver"
depends=('zsh')
provides=("zsh-segment=$pkgver")
conflicts=('zsh-segment')
options=('!strip' '!debug')
source_x86_64=("$_release/zsh-segment-$pkgver-linux-x86_64.tar.gz")
source_aarch64=("$_release/zsh-segment-$pkgver-linux-aarch64.tar.gz")
sha256sums_x86_64=('59ac534cdc5050606d474c6732fd82f411d300872051bc50e2a7bb9c9038125f')
sha256sums_aarch64=('90eb4734d0f1ed5ab71c99b650540d0055aec624918070d290fe086510667172')

package() {
    cd "$srcdir/zsh-segment-$pkgver"
    local plugin="$pkgdir/usr/share/zsh/plugins/zsh-segment"
    install -Dm644 zsh-segment.plugin.zsh -t "$plugin"
    install -Dm644 zsh/*.zsh -t "$plugin/zsh"
    install -Dm755 bin/zsh-segment -t "$pkgdir/usr/lib/zsh-segment"
    ln -sr "$pkgdir/usr/lib/zsh-segment" "$plugin/bin"
    install -Dm644 LICENSE licenses/*.txt -t "$pkgdir/usr/share/licenses/$pkgname"
    install -Dm644 manual/installation.md -t "$pkgdir/usr/share/doc/$pkgname"
}
