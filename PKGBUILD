# Maintainer: WingsButterfly <butterflywings1848@outlook.com>
pkgname=rtk-noavx-bin
pkgver=1.3.0
pkgrel=1
pkgdesc='CLI proxy that reduces LLM token consumption by 60-90% on common dev commands (baseline x86_64, no-AVX build)'
arch=('x86_64')
url='https://github.com/rtk-ai/rtk'
license=('Apache-2.0' 'LicenseRef-BUSL-1.1')
provides=('rtk')
conflicts=('rtk')
source=("${pkgname}-${pkgver}.tar.gz::https://github.com/wings1848/rtk/releases/download/v1.3.0/rtk-noavx-v1.3.0-x86_64-unknown-linux-musl.tar.gz")
sha256sums=('35f0f8a4650a671ccdf60adabf9eb02c0c6efb9ab6102e6162f7ea3bb68966f6')

package() {
    install -Dm755 rtk -t "${pkgdir}/usr/bin/"
    install -Dm644 LICENSE -t "${pkgdir}/usr/share/licenses/${pkgname}/"
    if [[ -f LICENSE-ENGINE ]]; then
        install -Dm644 LICENSE-ENGINE -t "${pkgdir}/usr/share/licenses/${pkgname}/"
    fi
}
