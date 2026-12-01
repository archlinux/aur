# Maintainer: Ednition <noreply@ednition.com>

pkgname=ednition-catapult
pkgver=0.28.2
pkgrel=1
pkgdesc="Catapult CLI — deploy and manage containerized apps on AWS (prebuilt binary)"
arch=('x86_64' 'aarch64')
url="https://catapultapp.io"
license=('custom')
provides=('catapult')
conflicts=('catapult')
source_x86_64=("https://dl.catapultapp.io/cli/v0.28.2/catapult_0.28.2_linux_x86_64.tar.gz")
sha256sums_x86_64=('293cce628e125f03e3783045a8fddce97c054193c55f756ae29dcfd8b4f4c9d9')
source_aarch64=("https://dl.catapultapp.io/cli/v0.28.2/catapult_0.28.2_linux_arm64.tar.gz")
sha256sums_aarch64=('e0854b620bcedd993663fdb4ff1256c309d63f8f1791739328e7a4e7077c4ad4')

package() {
  install -Dm755 "./catapult" "${pkgdir}/usr/bin/catapult"
  install -Dm644 "./README.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"
}
