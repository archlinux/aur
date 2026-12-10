# Maintainer: Ednition <noreply@ednition.com>

pkgname=ednition-catapult
pkgver=0.30.0
pkgrel=1
pkgdesc="Catapult CLI — deploy and manage containerized apps on AWS (prebuilt binary)"
arch=('x86_64' 'aarch64')
url="https://catapultapp.io"
license=('custom')
provides=('catapult')
conflicts=('catapult')
source_x86_64=("https://dl.catapultapp.io/cli/v0.30.0/catapult_0.30.0_linux_x86_64.tar.gz")
sha256sums_x86_64=('34a443c761a2680672e532fcec6b9f04edb32e44aa6eca7f687e99895d573602')
source_aarch64=("https://dl.catapultapp.io/cli/v0.30.0/catapult_0.30.0_linux_arm64.tar.gz")
sha256sums_aarch64=('a79e5c2e1810c46b61a7b1cc0abd77dc3a6daff506e8a3e66cbbeddb12273ac2')

package() {
  install -Dm755 "./catapult" "${pkgdir}/usr/bin/catapult"
  install -Dm644 "./README.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"
}
