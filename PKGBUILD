# Maintainer: Guru <anjanaya@gmail.com>
pkgname=lakeserve-bin
pkgver=0.2.1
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
sha256sums_x86_64=('b9ccf9acd898f674aa558af538cc61597683762740483a35477a714b5f93ca8b')
sha256sums_aarch64=('933c3942836b816ba552404c1625d19c89b30bcbadb53ce79d970c804db41c01')

package() {
    install -Dm755 lakeserve "${pkgdir}/usr/bin/lakeserve"
    install -Dm644 -t "${pkgdir}/usr/share/licenses/${pkgname}" LICENSE NOTICE THIRD-PARTY-LICENSES.txt
}
