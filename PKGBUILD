# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=nakama-bin
pkgver=3.43.1
pkgrel=1
pkgdesc="Scalable open-source game backend server: multiplayer, matchmaking, leaderboards, chat, and social features for games"
arch=('x86_64' 'aarch64')
url="https://github.com/heroiclabs/nakama"
license=('Apache-2.0')
depends=('glibc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/nakama-${pkgver}-linux-amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/nakama-${pkgver}-linux-arm64.tar.gz")
sha256sums_x86_64=('f195fdce5bbf3b1978fae117fc3c1de1cef8b2df3fcad434ce4d7128a6b4f3ba')
sha256sums_aarch64=('0bb3122bef0510c750eefcb558a0060d71ff791e57ba7e1dc6846e1823f23c3d')

package() {
  install -Dm755 "nakama" "${pkgdir}/usr/bin/nakama"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
