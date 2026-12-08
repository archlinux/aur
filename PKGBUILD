# Maintainer: Ednition <noreply@ednition.com>

pkgname=ednition-catapult
pkgver=0.29.0
pkgrel=1
pkgdesc="Catapult CLI — deploy and manage containerized apps on AWS (prebuilt binary)"
arch=('x86_64' 'aarch64')
url="https://catapultapp.io"
license=('custom')
provides=('catapult')
conflicts=('catapult')
source_x86_64=("https://dl.catapultapp.io/cli/v0.29.0/catapult_0.29.0_linux_x86_64.tar.gz")
sha256sums_x86_64=('294564ee436537fbadf259dbfe80473833ea81ca46e721f86d3d08376fae0705')
source_aarch64=("https://dl.catapultapp.io/cli/v0.29.0/catapult_0.29.0_linux_arm64.tar.gz")
sha256sums_aarch64=('5b3d5127ad072870ab40f1ac6f9c5490fc57a57324887be9f258b1fbffc8609a')

package() {
  install -Dm755 "./catapult" "${pkgdir}/usr/bin/catapult"
  install -Dm644 "./README.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"
}
