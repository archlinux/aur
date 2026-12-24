# Maintainer: Phorcys <aur@phorcys.net>
pkgname=coder-bin
pkgver=2.40.4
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
sha256sums_x86_64=('37dca976518546702595ae758dbdb9620fcb95ab62ee7951bc0efda009dd3d8a')
sha256sums_aarch64=('2b3f30faaad5d60770b4eb7b64c8de04691a1d295dd388810bccf5a162009804')
sha256sums_armv7h=('8ae5e10274dc7805ce3404e22f0b0dc0cf0be0420a6539f739e7328f45f2758f')
