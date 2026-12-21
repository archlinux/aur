# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=clicd-bin
pkgver=1.1.43
pkgrel=1
pkgdesc="CLICD is a lightweight LXC/KVM virtualization management panel featuring a web console, batch operations, image management, NAT networking, IPv6 allocation, WebSSH, VNC, resource and bandwidth controls, security monitoring, and delegated user access"
arch=('x86_64' 'aarch64')
url="https://github.com/MengMengCode/CLICD"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/MengMengCode/CLICD/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/clicd-linux-amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/clicd-linux-arm64.tar.gz")
sha256sums=('c71d239df91726fc519c6eb72d318ec65820627232b2f796219e87dcf35d0ab4')
sha256sums_x86_64=('f8fa75466d72a1ad35dda439d7800a4fe0d235694e6fa582f5a11480b87e8492')
sha256sums_aarch64=('dbc79fe24a8af7ad563f74b081f2599c9a7d35ef5b661d51a68deb3964a13402')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="clicd-linux-amd64" ;;
    aarch64) _dir="clicd-linux-arm64" ;;
  esac
  install -Dm755 "${_dir}/clicd" "${pkgdir}/usr/bin/clicd"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
