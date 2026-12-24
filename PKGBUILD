# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=reformed-agent-bin
pkgver=0.25.8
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
sha256sums_x86_64=('0a0dc16e4614f31a343888d4b4b3bb264d43caa6ac65892c74a510c117a0d842')
sha256sums_aarch64=('6ed584a473778b7a74ece15be10eaa507c40c81d8c4942a9651cfa49d5a1fb70')

package() {
  install -Dm755 "reformed" -t "${pkgdir}/usr/bin"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-NOTICE" "${pkgdir}/usr/share/licenses/${pkgname}/NOTICE"
}
