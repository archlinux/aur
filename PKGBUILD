_pkgname=ddns-go
pkgname=${_pkgname}-bin
pkgver="7.0.3"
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
sha256sums_x86_64=('a8872f5e69dcb3c5147fa59e7f2a90b892b2413bc9599efc3d33f6313e3e09f6')
sha256sums_i686=('bcd42d4a47ac476a581eea1b5068917d89397bffab9c218d7fc99af8238e42a3')
sha256sums_aarch64=('30927323ad33ea76b0a80e684628e421ae19fbdf6d7317888218567a4f63b32d')
sha256sums_armv7h=('b3e5f7909e43cf38263c47570546fa7d1bdc8b47dccbe3a850e45cce5d1e50b3')
sha256sums_armv6h=('df796c7f56ebc0497e2e235b360a0ade93c60db482bc3b43c9e1604b2967ebec')
sha256sums_armv5tel=('80ee694ac68f3f25ebc1fd670f51a19f2113f260d6f6703254d766446d9a9712')
sha256sums_mips=('008057c3dd3ae1882f602c3b31538e5c320ebfd69b046952bd0280f14746d893')
sha256sums_mipsel=('366e4d08bf2db5bbb7f0e9021489ed90fd375f14b7d8b9948a22d715d8f05a23')
sha256sums_mips64=('a311fb31365e67c7a0694403cc39017175e39ff16c3de4604980f29d96d65e97')
sha256sums_mips64el=('970b3386de32f82608022c39e4841312f4da8c0b75d2f377867187436192794f')
sha256sums_riscv64=('189a0dd0c92931922cbe623c8079194199dc680b2748df8c6a3ae816e5a430ff')
install=ddns-go.install

package() {
    install -Dm755 "${_pkgname}" "${pkgdir}/usr/bin/${_pkgname}"
    install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${_pkgname}/LICENSE"
    install -Dm644 "${_pkgname}.service" "${pkgdir}/usr/lib/systemd/system/${_pkgname}.service"
    mkdir -p "${pkgdir}/etc/ddns-go"
    chmod 700 "${pkgdir}/etc/ddns-go"
}
