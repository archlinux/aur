_pkgname=ddns-go
pkgname=${_pkgname}-bin
pkgver="7.0.8"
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
sha256sums_x86_64=('335bf81a68edb07189ef9fef5a8ebf6a0bbc2988c46affb24cea447f8a682fca')
sha256sums_i686=('5cc557b6ada92b70abefe5466b0a5798ef759aea2e96cebfc085106de31ac4b1')
sha256sums_aarch64=('3d41c7e813b14680ad73280bc237b1ce4f3e86e6743d7cd6a33886f2e2573c86')
sha256sums_armv7h=('de1b4b92982bb7fd0b072fdb5557ffc3ad0dd695470a4f8af3e2bb119d425fb8')
sha256sums_armv6h=('1a815996b5ce4e91f3220735ab0dda4e9030253fb4176c22ff0e343628a3d35f')
sha256sums_armv5tel=('a7e7e47d22b116444309408c97ce1c88b4984b01694455beb18002753250f94b')
sha256sums_mips=('8428c9c86d3cc71e1edebe7e0a7c4b7dabcdcc2b78b73ff38f98410c4b65a00a')
sha256sums_mipsel=('83448bd6bde7f8a1ac3c7f67d0028d4ecd16b98d21efdb234168fd6e65b3acda')
sha256sums_mips64=('917daa2f1cbe53ace0011bbcd3b84bace8d34d185a2397d74d545d9d5ed4d5ee')
sha256sums_mips64el=('9971ff1fcf4bb8f62c9e793ca9979ffac9f7e5c0a34faffd3dc33487442007f1')
sha256sums_riscv64=('1bd861a01e00522c693c2cafb5c3a80ece957166e1d7c50aad48415dfbe56f55')
install=ddns-go.install

package() {
    install -Dm755 "${_pkgname}" "${pkgdir}/usr/bin/${_pkgname}"
    install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${_pkgname}/LICENSE"
    install -Dm644 "${_pkgname}.service" "${pkgdir}/usr/lib/systemd/system/${_pkgname}.service"
    mkdir -p "${pkgdir}/etc/ddns-go"
    chmod 700 "${pkgdir}/etc/ddns-go"
}
