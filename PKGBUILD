#Maintainer: Dmytro Aleksandrov <alkersan@gmail.com>

pkgname=ookla-speedtest-bin
pkgver=1.3.0
pkgrel=1
pkgdesc="Speedtest CLI by Ookla"
depends=("ca-certificates")
conflicts=("speedtest-cli")
arch=("x86_64" "i686" "aarch64" "arm" "armv6h" "armv7h")
options=(!strip)
url="https://www.speedtest.net/apps/cli"
license=("custom:Ookla EULA")

source_x86_64=("https://install.speedtest.net/app/cli/ookla-speedtest-${pkgver}-linux-x86_64.tgz")
source_i686=("https://install.speedtest.net/app/cli/ookla-speedtest-${pkgver}-linux-i386.tgz")
source_aarch64=("https://install.speedtest.net/app/cli/ookla-speedtest-${pkgver}-linux-aarch64.tgz")
source_arm=("https://install.speedtest.net/app/cli/ookla-speedtest-${pkgver}-linux-armel.tgz")
source_armv6h=("https://install.speedtest.net/app/cli/ookla-speedtest-${pkgver}-linux-armel.tgz")
source_armv7h=("https://install.speedtest.net/app/cli/ookla-speedtest-${pkgver}-linux-armhf.tgz")

sha256sums_x86_64=('e0ab79b62393c1d8950ac35cbf49385544b7bc515b6d2c354475dbccca055a7d')
sha256sums_i686=('97356b34b36f81a0bb943c199c138dc58f7b030dc7c5d0251ef7ef44c1e4b1a7')
sha256sums_aarch64=('ef97c6f3c3717744e71ea986452599251c2f66105b84186fe7a364ebcb2279a6')
sha256sums_arm=('674354a1a2dbb52a5d4d91391307ab03a4956ba1b7cb8bd822631ae228b8d364')
sha256sums_armv6h=('674354a1a2dbb52a5d4d91391307ab03a4956ba1b7cb8bd822631ae228b8d364')
sha256sums_armv7h=('bc184230c0597b5c6c29c92d8087f517064697ee002d529143d6a65ed6fb373c')

package() {
  install -Dm755 "${srcdir}/speedtest" "${pkgdir}/usr/bin/speedtest"
  install -Dm644 "${srcdir}/speedtest.5" "${pkgdir}/usr/share/man/man5/speedtest.5"
}
