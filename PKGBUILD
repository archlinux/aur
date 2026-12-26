_pkgname=ddns-go
pkgname=${_pkgname}-bin
pkgver="6.18.5"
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
sha256sums_x86_64=('60e002fa7ec71b69d6dbb051b6924aba14f4acb76b181040d8f87428bf3fb415')
sha256sums_i686=('c24125942a81ee98f968fa80162a4ba98806dba13b5f1b31febb713beb492df2')
sha256sums_aarch64=('c1254f76844ccc575da87624ef77527609a5fcd99d30bc68fce439aca493ab4d')
sha256sums_armv7h=('b2c6df38bfda748c61eb04c361af90f70a9825ae1238ecd1e01e4df0fd8258b7')
sha256sums_armv6h=('b845f8fcf20247896a6c8abee06cf5d8874a85b71b85922bad9c652ea69c4564')
sha256sums_armv5tel=('dc1339b71f50b31d09e699b79e02a4c4e3e80ce4991dde7a5b0c194b27a362a0')
sha256sums_mips=('5e4bbf1e2dda471dcd1f225b33a85c66ec67c1330817fcf9e6f8431873f0d9eb')
sha256sums_mipsel=('a0844eacaca35e2e3931cde09d299e7f4723a68edad811f44517a507a813bc50')
sha256sums_mips64=('1666e716b9cbca1417b2135b18f7b04f0c017c9c9e725369e43dce0a5a26087d')
sha256sums_mips64el=('25ecf4a0ab461322f2b018b851a8a90652a3a3554e1ede298b41ddcab4c30a87')
sha256sums_riscv64=('a0a64bbbffddf111470cb091908c1d60ee1d00bd3e2d4ad7d648ea313c01e4a5')
install=ddns-go.install

package() {
    install -Dm755 "${_pkgname}" "${pkgdir}/usr/bin/${_pkgname}"
    install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${_pkgname}/LICENSE"
    install -Dm644 "${_pkgname}.service" "${pkgdir}/usr/lib/systemd/system/${_pkgname}.service"
    mkdir -p "${pkgdir}/etc/ddns-go"
    chmod 700 "${pkgdir}/etc/ddns-go"
}
