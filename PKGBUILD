# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=nats-surveyor-bin
pkgver=0.10.0
pkgrel=1
pkgdesc="Monitoring for NATS"
arch=('x86_64' 'aarch64')
url="https://github.com/nats-io/nats-surveyor"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/nats-surveyor-v${pkgver}-linux-amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/nats-surveyor-v${pkgver}-linux-arm64.tar.gz")
sha256sums_x86_64=('6de66cfdfdce5a572033c7beece1174736911943476980be89a9748f5c805448')
sha256sums_aarch64=('7d23adf83141dd72b89ac0ea9e0e851f9c25762e6cb948b24e2d9e6d8b0f65db')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="nats-surveyor-v${pkgver}-linux-amd64" ;;
    aarch64) _dir="nats-surveyor-v${pkgver}-linux-arm64" ;;
  esac
  install -Dm755 "${_dir}/nats-surveyor" "${pkgdir}/usr/bin/nats-surveyor"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
