# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=reformed-agent-bin
pkgver=1.0.0
pkgrel=1
pkgdesc="Autonomous AI agent with a terminal UI and a gateway for chat platforms"
arch=('x86_64' 'aarch64')
url="https://github.com/yungSNAT/reformed-agent"
license=('MIT')
depends=('glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/yungSNAT/reformed-agent/v${pkgver}/LICENSE"
        "${pkgname}-${pkgver}-NOTICE::https://raw.githubusercontent.com/yungSNAT/reformed-agent/v${pkgver}/NOTICE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/reformed-agent-linux-x86_64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/reformed-agent-linux-aarch64.tar.gz")
sha256sums=('cd6a67b7275f41ecad5814556c791075938caa0e460f9351457aa4e7ba0a068f'
            '4d76ee13e3425de53b2bbdefa6e3caae32eea1c574bbbe217baadaaf4e0c0b99')
sha256sums_x86_64=('2b38771868612f5bfe4f5ebf3c885903e4883a4a1ecf4ef843570e8cd7732559')
sha256sums_aarch64=('d8ff6fba839d24834287883609567202ef6f5309046da05cf4088c79ad3109fb')

package() {
  install -Dm755 "reformed" -t "${pkgdir}/usr/bin"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-NOTICE" "${pkgdir}/usr/share/licenses/${pkgname}/NOTICE"
}
