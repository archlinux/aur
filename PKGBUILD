# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=devvm-bin
pkgver=0.2.3
pkgrel=1
pkgdesc="One development VM for every project"
arch=('x86_64' 'aarch64')
url="https://github.com/devvmhq/devvm"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/devvm-${pkgver}-linux-amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/devvm-${pkgver}-linux-arm64.tar.gz")
sha256sums_x86_64=('a080351ac6afe8264b6dc25ae313f8596af9035fbf7847156e7877d91ae9f38d')
sha256sums_aarch64=('52f568e2cc9efac2c7cda207a0c6822e550102a41630ef02b71b1a4d6f7d75db')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="devvm-${pkgver}-linux-amd64" ;;
    aarch64) _dir="devvm-${pkgver}-linux-arm64" ;;
  esac
  install -Dm755 "${_dir}/devvm" "${pkgdir}/usr/bin/devvm"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
