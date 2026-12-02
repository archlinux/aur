# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=dot-agent-deck-bin
pkgver=0.51.7
pkgrel=1
pkgdesc="Collector for a terminal dashboard monitoring AI coding agent sessions"
arch=('x86_64' 'aarch64')
url="https://github.com/vfarcic/dot-agent-deck"
license=('MIT')
depends=('glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/vfarcic/dot-agent-deck/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64::${_dl}/dot-agent-deck-collector-linux-amd64")
source_aarch64=("${pkgname}-${pkgver}-aarch64-dot-agent-deck-collector::${_dl}/dot-agent-deck-collector-linux-arm64"
            "${pkgname}-${pkgver}-aarch64-dot-agent-deck::${_dl}/dot-agent-deck-linux-arm64")
sha256sums=('7b74d2ef93a75652bc4472402a7aaecb2325614228127ecab342c6fcd7d0699e')
sha256sums_x86_64=('99fa15720d7896c7215675331b14978a129e83ea6f0364d11b0bd17fb9224482')
sha256sums_aarch64=('95ebc1bb821c59badc1266a21b5d850b16774f10f76b474617190de5b6085edb'
                    '7bb5440f1f0b75c271e485e3ea5e896ef31ad206b5dc084204641bd60da23349')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/dot-agent-deck-collector"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
