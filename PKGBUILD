# Maintainer: fasterinnerlooper <shafiq.jetha@outlook.com>
pkgname=mdterm
pkgver=1.5.0
pkgrel=1
pkgdesc="Render Markdown files beautifully in the terminal"
arch=('x86_64' 'aarch64')
url="https://github.com/fasterinnerlooper/mdterm"
license=('MIT')
depends=('glibc')
source_x86_64=("https://github.com/fasterinnerlooper/mdterm/releases/download/v1.5.0/mdterm-linux-x64.tar.gz")
source_aarch64=("https://github.com/fasterinnerlooper/mdterm/releases/download/v1.5.0/mdterm-linux-arm64.tar.gz")
sha256sums_x86_64=('dbd8202847110f77cd2c52d0b809e5feaa3c4758cf4000f5fbbfd2566bdf854a')
sha256sums_aarch64=('3c2898d258a6c18884b96bc7e28b166d0d5338fbf7bc0d844956fc55a8235fe2')

package() {
    install -Dm755 "$srcdir/mdterm" "$pkgdir/usr/bin/mdterm"
    install -Dm644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm644 "$srcdir/THIRD-PARTY-NOTICES.md" "$pkgdir/usr/share/licenses/$pkgname/THIRD-PARTY-NOTICES.md"
}
