# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=dot-agent-deck-bin
pkgver=0.51.5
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
sha256sums_x86_64=('099d5fa0221a77aa210ace8c662acde05cde8c1ee260ec3605ad64a4d6be6463')
sha256sums_aarch64=('b12df4db1d891461dc342d37aa193ab744a1159d6b42d0c8804ad331b2db6d58'
                    'b3e321966f48de55ee21a85191c23eab2b4ec07efa8f5b51f3a2ce4efd7f5005')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/dot-agent-deck-collector"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
