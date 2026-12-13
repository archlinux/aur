# Maintainer: Luis Martinez <luis dot martinez at disroot dot org>
# Contributor: detiam <dehe_tian@outlook.com>
# Contributor: pallxk <aur@pallxk.com>
# Contributor: adiprasetya <ignilium.inc@gmail.com>
# Contributor: chenx_dust <chenx_dust@outlook.com>

pkgname=clash-rs-bin
pkgver=0.12.1
pkgrel=1
pkgdesc="A custom protocol, rule based network proxy software"
arch=(x86_64 armv7h aarch64 i686)
url="https://github.com/ibigbug/clash-rs"
license=(Apache-2.0)
depends=(glibc libgcc libgcc_s.so)
provides=(clash-rs)
conflicts=(clash-rs)
backup=(etc/clash-rs/config.yaml)
install="${pkgname}.install"
source=(clash-rs.service
        clash-rs@.service
        config.yaml)
source_x86_64=("${pkgname}-x86_64-${pkgver}::${url}/releases/download/v${pkgver}/clash-rs-x86_64-unknown-linux-gnu")
source_armv7h=("${pkgname}-armv7h-${pkgver}::${url}/releases/download/v${pkgver}/clash-rs-armv7-unknown-linux-gnueabihf")
source_aarch64=("${pkgname}-aarch64-${pkgver}::${url}/releases/download/v${pkgver}/clash-rs-aarch64-unknown-linux-gnu")
source_i686=("${pkgname}-i686-${pkgver}::${url}/releases/download/v${pkgver}/clash-rs-i686-unknown-linux-gnu")

sha256sums=('64c1b08fe40af101b5a113212e28aec7e91f63424bec85d50efc5b0fc9ce62ce'
            'c1629d3f5b48053616141076ad8d21031fbca84a352b123d9e3c5bad6406f4a7'
            'd6f1782c0a57591ef6b8c4c898fc7a883363ec45742ae41eee8b91eb68d90f05')
sha256sums_x86_64=('856ed9a587429c7b9644309f0e9864ca40ac39bc7c193dea00067ae8450b3320')
sha256sums_armv7h=('ecd471f4669d9b9a8dc80fdb6e422b6b4010d2660b1ce37559495d27c2c70acf')
sha256sums_aarch64=('bbed795bf79694766592f9e20f5d1f2782222d56e85e05bf48cb45932df3c7f6')
sha256sums_i686=('8ef073f1c0fa39a2e3cc6dad80769040462987af477ddce8419194f841d4d853')

package() {
    install -Dm755 "${pkgname}-${CARCH}-${pkgver}" "${pkgdir}/usr/bin/clash-rs"
    install -Dm644 config.yaml -t "${pkgdir}/etc/clash-rs/config.yaml"
    install -Dm644 clash-rs{,@}.service -t "${pkgdir}/usr/lib/systemd/system/"
}
