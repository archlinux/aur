# Maintainer: Phorcys <aur@phorcys.net>
pkgname=coder-bin
pkgver=2.40.1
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
sha256sums_x86_64=('904ed4ffd982218ba733e06f2a62af96d1d6675fbb8f5758cc24d15db1c53b5e')
sha256sums_aarch64=('b82e1c54fbd62c48c369c2acd23c5b6e9de4080c581284eca58e847f425d6aa8')
sha256sums_armv7h=('9d668d22ba06b601b59aae45d802b9a0e6b894735f4ee2a095e7c60001752cfa')
