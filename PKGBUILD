_pkgname=ddns-go
pkgname=${_pkgname}-bin
pkgver="7.0.7"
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
sha256sums_x86_64=('b0a52ec15e938d7b2d5e75aaaccf0a64ed1f813e6d1a086c28462a5661561f2b')
sha256sums_i686=('6d142770ebcba8446f34bf7537af708956d163c9b844e1d5c9c3b9f1b555a21d')
sha256sums_aarch64=('29650f995e137abd60dbbc495268700006e60298cfcc37298a453e9c7b3ba4e8')
sha256sums_armv7h=('d323af32c909e6f13416cb1b6221edf5b59cb6d9de9d2e007c74fb0d6b5626ac')
sha256sums_armv6h=('2ccb37c4d0c94ae86608054b70b2c419055b8b8c0f5c62685c363ce839db8950')
sha256sums_armv5tel=('26aa256eba3844ca4e442058f88f238f0d08093ffb072fb67f2c7786a33a855b')
sha256sums_mips=('fe9619b56bfcbdd616bcb26aecee1ee87377d4c5254efe717b354ab7bd4e0cec')
sha256sums_mipsel=('de11f967a3bbd24734f5cce9894e2dc54637079da49db4dda7589dc8d2122053')
sha256sums_mips64=('86f7becd3fcce52f907a4101c3ec1af351b474cfdaba9a2385f668b55e194fcb')
sha256sums_mips64el=('042354d570c82f73fe9886fa1b0c8cb0eeeebe597af4ca2d2524016d774bb8f3')
sha256sums_riscv64=('f3e97a2af8745eef213adf3a7b577be7e0ef5b0bcf066f44ec0cbedc332c9288')
install=ddns-go.install

package() {
    install -Dm755 "${_pkgname}" "${pkgdir}/usr/bin/${_pkgname}"
    install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${_pkgname}/LICENSE"
    install -Dm644 "${_pkgname}.service" "${pkgdir}/usr/lib/systemd/system/${_pkgname}.service"
    mkdir -p "${pkgdir}/etc/ddns-go"
    chmod 700 "${pkgdir}/etc/ddns-go"
}
