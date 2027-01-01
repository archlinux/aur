_pkgname=ddns-go
pkgname=${_pkgname}-bin
pkgver="7.0.9"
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
sha256sums_x86_64=('5cff9e36d416ed51cbb06bcf11314178f5286ccc01d5afdd96cdce08bcf75fb8')
sha256sums_i686=('f60cc222546deb7ace4ed547042d10124d005c898529e284ea50d01f35706aaa')
sha256sums_aarch64=('c793b4455ef82566c5874b59c614b4720aa79772f8a41bf401857f2052c6ccf2')
sha256sums_armv7h=('35adb830200f314b6eb64d247cdd773995d4e6bf17e41209d013f05c4f1cc226')
sha256sums_armv6h=('6bcae2a01ad518064e0104fa53fb6f14a614b292f5aacfecc07f485f5de753f7')
sha256sums_armv5tel=('4b439a5d0cf5f14445c97d90cab98b2537cd605c805f5c177211c45b45390880')
sha256sums_mips=('f973e690f6adb53ae50e8257196b02ddaeee5f86366171d2095db6fc686bb190')
sha256sums_mipsel=('e717d5a37f0ff8aba7a420605a8bc80bbece9158c3cfe266f3b0e0f8d74eef61')
sha256sums_mips64=('ed3bc82aa9423cb9e8ed211f452abb74dd4acd291cac45cf42bbf93c496bfc7b')
sha256sums_mips64el=('3b30b4d78c638a1d8863fbed08bfe7bb068c75298f2b9905eb435784669dce99')
sha256sums_riscv64=('55af631b5907666ae70fda12ffa1519d7b5dac17c6ab45d13005b84baae3bcba')
install=ddns-go.install

package() {
    install -Dm755 "${_pkgname}" "${pkgdir}/usr/bin/${_pkgname}"
    install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${_pkgname}/LICENSE"
    install -Dm644 "${_pkgname}.service" "${pkgdir}/usr/lib/systemd/system/${_pkgname}.service"
    mkdir -p "${pkgdir}/etc/ddns-go"
    chmod 700 "${pkgdir}/etc/ddns-go"
}
