# Maintainer: Wyrd Company <support@wyrd.company>
pkgname='dcb-bin'
pkgver='0.4.0'
pkgrel=1
pkgdesc='Build and run development containers'
arch=('x86_64' 'aarch64')
url='https://github.com/wyrd-company/devcontainer-builder'
license=('MIT')
provides=('dcb')
conflicts=('dcb')
options=('!strip')
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::https://repo.wyrd.foo/artifacts/dcb/0.4.0/dcb_0.4.0_linux_x86_64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::https://repo.wyrd.foo/artifacts/dcb/0.4.0/dcb_0.4.0_linux_aarch64.tar.gz")
sha256sums_x86_64=('d28b55ed84336f7877f58df5e76891367071154d9d7988e7960058a71d9d1868')
sha256sums_aarch64=('6e9ddb088713676ec2d026c9965688ae3b674c792b6968861def6d8e0a49bae6')

package() {
  install -Dm755 "${srcdir}/dcb" "${pkgdir}/usr/bin/dcb"
  install -Dm644 "${srcdir}/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 "${srcdir}/README.md" "${pkgdir}/usr/share/doc/dcb/README.md"
}
