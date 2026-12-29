_pkgname=ddns-go
pkgname=${_pkgname}-bin
pkgver="7.0.2"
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
sha256sums_x86_64=('0dbda6a17dff7668b66e40da7f684cbe6f19580b8957efd737cacb5cb65616d2')
sha256sums_i686=('99122c2fb948240d57b253573063288ff629df4aa724f7612bbdd3f5b1eb2aa6')
sha256sums_aarch64=('268f16afb19b98f3e5ab14a8e0bec1013d9255d7aae290a8c271cae38374e9aa')
sha256sums_armv7h=('730c14ccb1bc33936e9d4d966693f3a08d89430b0dcd32fc2d0437404d0341cc')
sha256sums_armv6h=('bf899c619eb16201cbab6c8598aec6327525108f580c6ddead7c329290eb8d6a')
sha256sums_armv5tel=('ca3e1ebb88cb79c47f6a81f79f9dc04f0f563467b0b0c91718f4b0e2b15d6ad4')
sha256sums_mips=('4757e40ca45f019a1e73339115b4a3a7dbe3f2e58a2d29aa9adf0bec25a0cf7a')
sha256sums_mipsel=('cb9b6e544042ddf0ef778f0ff92894c7d79726ebd933bf92506232c51cf072e5')
sha256sums_mips64=('849bb2d788d55c976363706527eb2cb68cb168708a28d7acbe9ee6e2ac71e4c8')
sha256sums_mips64el=('2505183df4c8127352800156fdfc86551d95bd33787dae96d803d90b4fa5ff69')
sha256sums_riscv64=('f8a65b338c36ab94c6df5d30b53b04798e0e6339458ef2d6b43a7859dcb15778')
install=ddns-go.install

package() {
    install -Dm755 "${_pkgname}" "${pkgdir}/usr/bin/${_pkgname}"
    install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${_pkgname}/LICENSE"
    install -Dm644 "${_pkgname}.service" "${pkgdir}/usr/lib/systemd/system/${_pkgname}.service"
    mkdir -p "${pkgdir}/etc/ddns-go"
    chmod 700 "${pkgdir}/etc/ddns-go"
}
