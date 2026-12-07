# Maintainer: Guru <anjanaya@gmail.com>
pkgname=lakeserve-bin
pkgver=0.2.0
pkgrel=1
pkgdesc="Low-latency, Spark Connect compatible SQL serving over Iceberg tables"
arch=('x86_64' 'aarch64')
url="https://github.com/contrastdata/lakeserve"
license=('Apache-2.0')
depends=('gcc-libs' 'glibc')
provides=('lakeserve')
conflicts=('lakeserve')
options=('!debug')
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::https://github.com/contrastdata/lakeserve/releases/download/v${pkgver}/lakeserve-linux-x86_64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::https://github.com/contrastdata/lakeserve/releases/download/v${pkgver}/lakeserve-linux-aarch64.tar.gz")
sha256sums_x86_64=('3a6b4ee9b8398966585b959bffaefb948b961ad1b7df8b189cc2be768b530411')
sha256sums_aarch64=('04c8f3a06794460069adeb8b89f0001211ef6744f1b9a10b27766e54ba322c3a')

package() {
    install -Dm755 lakeserve "${pkgdir}/usr/bin/lakeserve"
    install -Dm644 -t "${pkgdir}/usr/share/licenses/${pkgname}" LICENSE NOTICE THIRD-PARTY-LICENSES.txt
}
