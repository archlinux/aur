_pkgname=ddns-go
pkgname=${_pkgname}-bin
pkgver="6.18.2"
pkgrel="1"
pkgdesc='A simple, easy-to-use ddns service optimized for Chinese Mainland users'
license=('MIT')
arch=(
    "x86_64"
    "i686"
    "aarch64"
    "armv7h"
    "armv6h"
    "armv5tel"
    "mips"
    "mipsel"
    "mips64"
    "mips64el"
    "riscv64"
)

url="https://github.com/jeessy2/${_pkgname}"
provides=("${_pkgname}")
conflicts=("${_pkgname}")
source=("${_pkgname}.service" ddns-go.install)
source_i686=("${url}/releases/download/v${pkgver}/${_pkgname}_${pkgver}_linux_i386.tar.gz")
source_x86_64=("${url}/releases/download/v${pkgver}/${_pkgname}_${pkgver}_linux_x86_64.tar.gz")
source_aarch64=("${url}/releases/download/v${pkgver}/${_pkgname}_${pkgver}_linux_arm64.tar.gz")
source_armv5tel=("${url}/releases/download/v${pkgver}/${_pkgname}_${pkgver}_linux_armv5.tar.gz")
source_armv6h=("${url}/releases/download/v${pkgver}/${_pkgname}_${pkgver}_linux_armv6.tar.gz")
source_armv7h=("${url}/releases/download/v${pkgver}/${_pkgname}_${pkgver}_linux_armv7.tar.gz")
source_mips64=("${url}/releases/download/v${pkgver}/${_pkgname}_${pkgver}_linux_mips64_hardfloat.tar.gz")
source_mips64el=("${url}/releases/download/v${pkgver}/${_pkgname}_${pkgver}_linux_mips64le_hardfloat.tar.gz")
source_mips=("${url}/releases/download/v${pkgver}/${_pkgname}_${pkgver}_linux_mips_hardfloat.tar.gz")
source_mipsel=("${url}/releases/download/v${pkgver}/${_pkgname}_${pkgver}_linux_mipsle_hardfloat.tar.gz")
source_riscv64=("${url}/releases/download/v${pkgver}/${_pkgname}_${pkgver}_linux_riscv64.tar.gz")
# https://github.com/jeessy2/ddns-go/releases/download/v$pkgver/checksums.txt
sha256sums=('4a8086b2ef19c1c2f9c60f7cae5b852e6ce4a28a11709065f5099f001f8b6934'
            'caf121192d465753c553163c8cd6fe56b3a5d27edf9fbce489bb3c1e7c27fe65')
sha256sums_x86_64=('cbe27f30be6449f22a544e9feb4c964d91e0d55e7570635c61dc5997d75a7b59')
sha256sums_i686=('f95fa961132194818d275608f7866f94b442372bb9a33e93db4bb317ddefec35')
sha256sums_aarch64=('98ab717c0519096f98dbca59f423092e038e4ced5d284d086438437c3b3a3173')
sha256sums_armv7h=('ca98069d00f8c7dd50ef00f5dd7f63df1128185abd7374fd64fb9554bac8b056')
sha256sums_armv6h=('8bd984535e210cbddc825f13750f8cafc1074cd5f28d27d88f0cd7b044fe1f8a')
sha256sums_armv5tel=('a12d570145734edd9950c47e6d4f8cfa844591286319499821fe4b2324346780')
sha256sums_mips=('d42bce7553a9225b00e72e2bc51d727a948d938d48bcf67de5d3333e8494526b')
sha256sums_mipsel=('f2f821075d994b3348c9b0d2ed28779196c59c3e8825234ae609a9a27a7cc74b')
sha256sums_mips64=('e6d43d7ccb4f8a120b1b16902967e4bb1ea6206cc4ea749af55f22e36b22e37a')
sha256sums_mips64el=('94ac1e2cfa2869a10f5344ade4c7ee016d36e9c3b7172445fbf5fa2a6a9a505a')
sha256sums_riscv64=('1ddb1925e6a741b9800b8760e0962cc6ceea595386073a725f96213347d373da')
install=ddns-go.install

package() {
    install -Dm755 "${_pkgname}" "${pkgdir}/usr/bin/${_pkgname}"
    install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${_pkgname}/LICENSE"
    install -Dm644 "${_pkgname}.service" "${pkgdir}/usr/lib/systemd/system/${_pkgname}.service"
    mkdir -p "${pkgdir}/etc/ddns-go"
    chmod 700 "${pkgdir}/etc/ddns-go"
}
