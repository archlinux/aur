# Maintainer: Phorcys <aur@phorcys.net>
pkgname=coder-bin
pkgver=2.40.0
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
sha256sums_x86_64=('9c06db4a22260ecb3cea6aace490ec1bfb1a924d73c2a0bbe8eb085d697af30a')
sha256sums_aarch64=('c40afa483f2853cdafcf73a5a1d1d40f0ca4343a5ffdf23dd145aed0a5f55cea')
sha256sums_armv7h=('23a3db5b23cc5e9f233d33bb9e668447d5f55acc1f7b02bead3cbb6c75b0cec9')
