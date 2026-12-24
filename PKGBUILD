_pkgname=ddns-go
pkgname=${_pkgname}-bin
pkgver="6.18.4"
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
sha256sums_x86_64=('40e2d68b1df636f4a5cf4571ae98726c9ad72641e6e9bed4ac326f1876a28b7a')
sha256sums_i686=('eed2f55044c4c4386c6536ea0c1ae2fd45f5afd8cdfc579dd23c08c861c5377a')
sha256sums_aarch64=('779a27c521681360f2e730cda9041b5947e156729ed16388b027684bdb027757')
sha256sums_armv7h=('3ac6d4835a557863e22bf0942da19a8a06685d172ae149f10914f6abf5f3395c')
sha256sums_armv6h=('3fddb20c16a6b7561c8cf15724269d3322ae6fcf22a150dfade60b2e25e17e95')
sha256sums_armv5tel=('1e4095b8f0e00d24f7170d95d7f63035ebe64a14190e0032b0b63354882956f1')
sha256sums_mips=('86a0e5b23cc8350d52c85dc8bd16118e11ff50a1b2391a498b4225bccd211760')
sha256sums_mipsel=('1ad3dfb7aac64ca210f074d2a3f3f446e29e65fb47b378e2f84f3bcdcc729baa')
sha256sums_mips64=('1f0fafcf9f3eaab514c898141c5f545f0ba60316350e98742d4bb3478e52f44e')
sha256sums_mips64el=('cec84f829ebf346b088864cb78435021280e367535c7cbe92e7be8cc723dd77e')
sha256sums_riscv64=('0ce75c4f2f3c0febfae8e3e3d0051713be2317b99593b88df6662845acecdf13')
install=ddns-go.install

package() {
    install -Dm755 "${_pkgname}" "${pkgdir}/usr/bin/${_pkgname}"
    install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${_pkgname}/LICENSE"
    install -Dm644 "${_pkgname}.service" "${pkgdir}/usr/lib/systemd/system/${_pkgname}.service"
    mkdir -p "${pkgdir}/etc/ddns-go"
    chmod 700 "${pkgdir}/etc/ddns-go"
}
