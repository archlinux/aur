# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=reformed-agent-bin
pkgver=0.25.10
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
            '613240459d4bd3d0440f7170558deabb0689d1d09367d2edaa2e94566fe38f4b')
sha256sums_x86_64=('c2f874b3bfff8c444c604e8dd7e4285cfe5a02d9096365222314f0041a3252f3')
sha256sums_aarch64=('f754cd8f0e0ee14562c5080efe446c630c3417678b1ef56e5130c43d32411627')

package() {
  install -Dm755 "reformed" -t "${pkgdir}/usr/bin"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-NOTICE" "${pkgdir}/usr/share/licenses/${pkgname}/NOTICE"
}
