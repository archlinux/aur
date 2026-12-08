_pkgname=ddns-go
pkgname=${_pkgname}-bin
pkgver="6.18.1"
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
sha256sums_x86_64=('a2dde158359f34db3155dd954aced0658b302ff17f44bbc873e578fbf9e80dd9')
sha256sums_i686=('3f1ad14e4276006270f3862fdf486b96cad04ca3f440b75e3fa00a47a0627694')
sha256sums_aarch64=('472a8ea57381cfcd00ca22cab198e88bba347d7c1a0df6967517a30fcca082f3')
sha256sums_armv7h=('c14cb073bd9b0d4d681b610bedba5518df0a4d9acacf85221f2fba82cff6ce41')
sha256sums_armv6h=('a1f5e9f8bdf50ac5f862a9db3c6aa229b610119f93ccfd69dbd6d59f1fe15f7a')
sha256sums_armv5tel=('58090536faafb8602c37bf87eb9117281d4be73a06766a95b6978169740f0988')
sha256sums_mips=('f62dacfbcb098a201529a4a94f251bd9af7bcea6e610e68ef51290f6914c6a42')
sha256sums_mipsel=('f7200152fa61161c3bb47ce90fa814c856a995f6b9e23181551809659f74e15a')
sha256sums_mips64=('ac835a96c3017905c7aff0442c18547100ba71bd43c10eb9e769f9d6c7774203')
sha256sums_mips64el=('a399c183cea4a33e9c134ecfce27ac7df51849367c2042b867784ae6ccc02a2f')
sha256sums_riscv64=('3cf01b35aa9d743d62fe3466aaf80a3f6415d82ce61e79a849f9ff15c4464caf')
install=ddns-go.install

package() {
    install -Dm755 "${_pkgname}" "${pkgdir}/usr/bin/${_pkgname}"
    install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${_pkgname}/LICENSE"
    install -Dm644 "${_pkgname}.service" "${pkgdir}/usr/lib/systemd/system/${_pkgname}.service"
    mkdir -p "${pkgdir}/etc/ddns-go"
    chmod 700 "${pkgdir}/etc/ddns-go"
}
