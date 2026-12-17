# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=olaf-bin
pkgver=4.1.1
pkgrel=1
pkgdesc="Lightweight, portable acoustic fingerprinting system"
arch=('x86_64' 'aarch64')
url="https://github.com/JorenSix/Olaf"
license=('AGPL-3.0-only' 'LGPL-2.1-or-later' 'OLDAP-2.8')
depends=('glibc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/JorenSix/Olaf/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/olaf_cli-linux-x86_64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/olaf_cli-linux-aarch64.tar.gz")
sha256sums=('d11d906d7e29af95d28b051cd89a064bb25ae27a5c407c9994626c47e13bdc8f')
sha256sums_x86_64=('7ae2e1f3ee0234f0e2264a79b3f21c5b303a6c954ff70c7a41ac62d0a8e41eba')
sha256sums_aarch64=('ca2be4a493f9cd6d77a3882266efe19e0e0f22591b60b773b5ed7aee951efe2e')

package() {
  install -Dm755 "olaf" "${pkgdir}/usr/bin/olaf"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 -t "${pkgdir}/usr/share/licenses/${pkgname}" COPYING.LGPLv2.1 FFmpeg.md LMDB-COPYRIGHT LMDB-LICENSE
  install -Dm644 vendor/gbr/NOTICE "${pkgdir}/usr/share/licenses/${pkgname}/gbr-NOTICE"
}
