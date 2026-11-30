# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=ccswitch-bin
pkgver=0.1.4
pkgrel=1
pkgdesc="Switch between multiple Claude Code accounts from the command line"
arch=('x86_64' 'aarch64')
url="https://github.com/mysqto/ccswitch"
license=('MIT')
depends=('glibc' 'libgcc')
optdepends=('claude-code: launch sessions and sign in to accounts')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/ccswitch-v${pkgver}-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/ccswitch-v${pkgver}-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('5af532aa088734633b3c8a2285c1ece47211135cf099a1316d273d58dbfd1398')
sha256sums_aarch64=('e1dfd96e149200bef9abc1420ad671d911b73106e83313effeb58e7e63bf319c')

package() {
  install -Dm755 "ccswitch" "${pkgdir}/usr/bin/ccswitch"
  install -Dm644 <(./ccswitch completions bash) "${pkgdir}/usr/share/bash-completion/completions/ccswitch"
  install -Dm644 <(./ccswitch completions zsh) "${pkgdir}/usr/share/zsh/site-functions/_ccswitch"
  install -Dm644 <(./ccswitch completions fish) "${pkgdir}/usr/share/fish/vendor_completions.d/ccswitch.fish"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
