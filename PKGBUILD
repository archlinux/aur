# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=dot-agent-deck-bin
pkgver=0.52.2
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
sha256sums_x86_64=('e3c29cf4eec7ffa2b19c8e9aa9c1eef531df4ef31e9375da7ad61817cf9bf102')
sha256sums_aarch64=('e0a02e1ebc6aa9ab00709ba1cd0bc3eef31f838ba9201d04d5ee56c4e9bab81d'
                    'dabbdc908b1937c4741e0153940ed97e86410779efcce039035d07358d2a0c9d')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/dot-agent-deck-collector"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
