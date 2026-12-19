_pkgname=ddns-go
pkgname=${_pkgname}-bin
pkgver="6.18.3"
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
sha256sums_x86_64=('1983c3086eb284670647040e6be2a36849446fe5dc2159b3d1a689193e5d1871')
sha256sums_i686=('3762ad3586fde9ab67c4917a7fba29453d1ce55492adfd786db66529c5bb398e')
sha256sums_aarch64=('8438b1abdcec9e93d3ed1e226f23a34123e90d98148a0cdb8d47734a74ca945e')
sha256sums_armv7h=('a1bfdae380bfc7cb0d2197bbc6db2c8c8ea0c0b7da88297e2e56d28dab98b538')
sha256sums_armv6h=('32772bbc715341ae7f7ac0173af79561b54fe158ab23e0e3c367ff7701a682a6')
sha256sums_armv5tel=('dcceaf9dcce5665d196e18c85c4eafe724ecfe3c66c6bd97e74aec1b6afad32b')
sha256sums_mips=('ae322cace75d5e987a8b2d03cd9171f7980a5e3bb23a4b096ae87415fc7ccfd4')
sha256sums_mipsel=('f67d34f654f4bf9d586246d6ec529dccae46bfee0622cdc0de1732ac38e08fc1')
sha256sums_mips64=('40864ea886693c426e46fc9e931b9caa9c2dbea0eefd2181dce03202a392a5cc')
sha256sums_mips64el=('a3afa6e156adb1917902a816f55f0ba0e68edd5a28f1c09cd70b5cc1edefc0bd')
sha256sums_riscv64=('88b6b51e5739d1983c31f873be460921dcc5021773f8efc6164c83226e2e7a67')
install=ddns-go.install

package() {
    install -Dm755 "${_pkgname}" "${pkgdir}/usr/bin/${_pkgname}"
    install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${_pkgname}/LICENSE"
    install -Dm644 "${_pkgname}.service" "${pkgdir}/usr/lib/systemd/system/${_pkgname}.service"
    mkdir -p "${pkgdir}/etc/ddns-go"
    chmod 700 "${pkgdir}/etc/ddns-go"
}
