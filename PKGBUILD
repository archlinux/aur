# Maintainer: Ednition <noreply@ednition.com>

pkgname=ednition-catapult
pkgver=0.28.1
pkgrel=1
pkgdesc="Catapult CLI — deploy and manage containerized apps on AWS (prebuilt binary)"
arch=('x86_64' 'aarch64')
url="https://catapultapp.io"
license=('custom')
provides=('catapult')
conflicts=('catapult')
source_x86_64=("https://dl.catapultapp.io/cli/v0.28.1/catapult_0.28.1_linux_x86_64.tar.gz")
sha256sums_x86_64=('a746d5a2ae87dfea0f9136e8c7f2d9b895c9888d7940c6858960d30b16e879d3')
source_aarch64=("https://dl.catapultapp.io/cli/v0.28.1/catapult_0.28.1_linux_arm64.tar.gz")
sha256sums_aarch64=('4d45e72ea3fd7af039b96d4bbadba4e4c437b689e4e2af514c6cccb315ed4811')

package() {
  install -Dm755 "./catapult" "${pkgdir}/usr/bin/catapult"
  install -Dm644 "./README.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"
}
