# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=dot-agent-deck-bin
pkgver=0.51.6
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
sha256sums_x86_64=('4e9253b578b997422b6b9b268944ae90586637369bcb51438153f2a175d1bcc9')
sha256sums_aarch64=('63fcf08e87ac21e4a3abb660bfc4af3edf6957b99929428c265cd859d9c3eb98'
                    'f2fb207ef25bda6c228ffe57d2fc1015ced776cd4bc116e07dde134d42c30faa')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/dot-agent-deck-collector"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
