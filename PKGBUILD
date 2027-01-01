_pkgname=ddns-go
pkgname=${_pkgname}-bin
pkgver="7.0.10"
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
sha256sums_x86_64=('545fe78975e2fb470a7246d8725a43f3e486c87e57ed007f6e1dda7617122823')
sha256sums_i686=('1d081efdc1af6d11e021c9a50559852cee16a7a4e34558f5b5782e3883591b95')
sha256sums_aarch64=('873345d9420f7809fe9263b4d0588221c2a41edc9b2a11b200f00bdbdd41de77')
sha256sums_armv7h=('7b1a842e3083201119c0117958cb393159e0e015859093f5dc4b508da3bc4296')
sha256sums_armv6h=('c29e9c881d01dbdb9067ade9fc8791a509493f001a0c724fe62b0192a634ec91')
sha256sums_armv5tel=('f8406f34913e8b89e071960c627ba048ad9fca8424b88bfab8c7f6aea7743904')
sha256sums_mips=('f3de6b6278c669d24bfb20ef30dfd72f6532825cb570f62e3ae4cb7239cfaa5f')
sha256sums_mipsel=('b5805a1e8c0fa22feb1d3643dba53aa05d4c141e64eb0126c717f1402de4e34f')
sha256sums_mips64=('4d2b98047e819ae4a97c97923cbf2975f876338431cef8d38e1d91c72a30f0d2')
sha256sums_mips64el=('c9143cdad332c11fdf1214766cffb132052b91ee0b130a52baab5b97864082df')
sha256sums_riscv64=('03811330b199686b6a4cb51acb40c179c912638c1c356e80ebdc2bacbedd3d21')
install=ddns-go.install

package() {
    install -Dm755 "${_pkgname}" "${pkgdir}/usr/bin/${_pkgname}"
    install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${_pkgname}/LICENSE"
    install -Dm644 "${_pkgname}.service" "${pkgdir}/usr/lib/systemd/system/${_pkgname}.service"
    mkdir -p "${pkgdir}/etc/ddns-go"
    chmod 700 "${pkgdir}/etc/ddns-go"
}
