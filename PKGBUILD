# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=nakama-bin
pkgver=3.43.0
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
sha256sums_x86_64=('12cd6ace1f24da4723dab1d5ffc4290dc2697a9fc529618b99b351fd2a8bdd1d')
sha256sums_aarch64=('60d0bb21e8641851b94253cb6c63813987fe4094081ba4ecd768477c4800a816')

package() {
  install -Dm755 "nakama" "${pkgdir}/usr/bin/nakama"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
