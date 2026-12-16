# Maintainer: Phorcys <aur@phorcys.net>
pkgname=coder-bin
pkgver=2.40.2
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
sha256sums_x86_64=('45cced9f3ee93111ebc88b3d38cf0a0d85b0e3bb83a66c1bea9fa8af55ceda6b')
sha256sums_aarch64=('7d1c7c4e875de241e92e0b0b430e2120bc040e1d49e5ac7d9044d56897680df4')
sha256sums_armv7h=('7b220c04924fe2445f18a0cb4d61c99a76a05f402e182891c907cebee34724ba')
