# Maintainer: Phorcys <aur@phorcys.net>
pkgname=coder-bin
pkgver=2.40.3
pkgrel=1
pkgdesc="Remote development environments on your infrastructure provisioned with Terraform"
arch=("x86_64" "aarch64" "armv7h")
url="https://coder.com"
license=("Proprietary")
provides=('coder' 'coder-client')
conflicts=('coder' 'coder-client' 'coder-oss' 'coder-oss-client')

source_x86_64=("https://github.com/coder/coder/releases/download/v${pkgver}/coder_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("https://github.com/coder/coder/releases/download/v${pkgver}/coder_${pkgver}_linux_arm64.tar.gz")
source_armv7h=("https://github.com/coder/coder/releases/download/v${pkgver}/coder_${pkgver}_linux_armv7.tar.gz")

package() {
	cd "$srcdir"

	install -Dm755 coder "${pkgdir}/usr/bin/coder"
}
sha256sums_x86_64=('8eeac81e084bf686bbb6a49c520b75270d760cb23d8c80f095ba5c9600cf0f4e')
sha256sums_aarch64=('2047f7d32c3f28a962434cb2a82cc1e07afe8861f32286c66b36c02f53eb3ff9')
sha256sums_armv7h=('5d19401cd85dc0404dd374cd69e7ea4f45744a6ae118290cb4a8d5a1ace245b0')
