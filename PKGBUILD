# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=rp6502-bin
pkgver=0.46
pkgrel=1
pkgdesc="Emulator for the RP6502 Picocomputer"
arch=('x86_64' 'aarch64')
url="https://github.com/picocomputer/rp6502"
license=('BSD-3-Clause')
depends=('glibc' 'libgcc' 'libglvnd' 'libpulse' 'libstdc++' 'libx11' 'libxcursor' 'libxi')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/picocomputer/rp6502/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/rp6502-${pkgver}-linux-x86_64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/rp6502-${pkgver}-linux-aarch64.tar.gz")
sha256sums=('b81e26bbde4758d5c7d2c15bb25028fcc7d04504c4769da267f10d6ba1b1989b')
sha256sums_x86_64=('fdd9ded64f444fa6d9f559f46cad8bfda052bab85b5b3d61dd11f937cfa91dbc')
sha256sums_aarch64=('d117ea7fb826af3a602aa87d39392ae2a142d0f9f110a3458d675d7a2e58fd29')

package() {
  install -Dm755 "rp6502-emu" "${pkgdir}/usr/bin/rp6502-emu"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
