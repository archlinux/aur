_pkgname=ddns-go
pkgname=${_pkgname}-bin
pkgver="7.0.5"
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
sha256sums_x86_64=('b07357397f5f259e7998ba18c7d4df9a13a184671da7a353ccfed46330900508')
sha256sums_i686=('0c3b8f34c03e1fcf0874faf03622c966782f282dd689c4915f3aef34cd844a91')
sha256sums_aarch64=('e6c8aff37d78b43e8e5df7faefeafcb6f328d9f8691cb1304e781c176a3d7715')
sha256sums_armv7h=('e735a392c76aa0dfb9819e22c7892e29347cff354cbecef22470f06dbf150980')
sha256sums_armv6h=('b6683e2ee03946865f33b817adf9e5c3e4c6c523af1fe1456383f154cbaf2f1b')
sha256sums_armv5tel=('d5ba699d5eac9dba011b77ef2c77ec547b2dc636cb9529047d24bfd97083dff1')
sha256sums_mips=('0fe8c96c0bdb64f309cc40ae795bacc556b5f2fd2f2a387cc894942632af1a1d')
sha256sums_mipsel=('9b351912ec27481f67f846cd927c9423253ff843c76115203e62ddb19e2f43ed')
sha256sums_mips64=('5dc7fab823fc0578cb8466b371830020853a140c21881f098178654b2d3687f4')
sha256sums_mips64el=('c4fea475442a0a50b42011ce06e54f25934af99b3b610f30444e959d12630f4a')
sha256sums_riscv64=('fc1e45aed358d10180841d2be6e2fd23fa283f411fc80a8b3b7f012665eaa9fd')
install=ddns-go.install

package() {
    install -Dm755 "${_pkgname}" "${pkgdir}/usr/bin/${_pkgname}"
    install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${_pkgname}/LICENSE"
    install -Dm644 "${_pkgname}.service" "${pkgdir}/usr/lib/systemd/system/${_pkgname}.service"
    mkdir -p "${pkgdir}/etc/ddns-go"
    chmod 700 "${pkgdir}/etc/ddns-go"
}
