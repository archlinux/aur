# Maintainer: WingsButterfly <butterflywings1848@outlook.com>
pkgname=rtk-noavx-bin
pkgver=1.4.0
pkgrel=1
pkgdesc='CLI proxy that reduces LLM token consumption by 60-90% on common dev commands (baseline x86_64, no-AVX build)'
arch=('x86_64')
url='https://github.com/rtk-ai/rtk'
license=('Apache-2.0' 'LicenseRef-BUSL-1.1')
provides=('rtk')
conflicts=('rtk')
source=("${pkgname}-${pkgver}.tar.gz::https://github.com/wings1848/rtk/releases/download/v1.4.0/rtk-noavx-v1.4.0-x86_64-unknown-linux-musl.tar.gz")
sha256sums=('c950019e557deda620051a03ba0e20820b769b4140b634524d597cf4a91f3019')

package() {
    install -Dm755 rtk -t "${pkgdir}/usr/bin/"
    install -Dm644 LICENSE -t "${pkgdir}/usr/share/licenses/${pkgname}/"
    if [[ -f LICENSE-ENGINE ]]; then
        install -Dm644 LICENSE-ENGINE -t "${pkgdir}/usr/share/licenses/${pkgname}/"
    fi
}
