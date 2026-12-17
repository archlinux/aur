# Maintainer: vbmithr <vb@luminar.eu.org>

pkgname=rustfs-cli-bin
pkgver=0.1.38
pkgrel=1
pkgdesc="A S3-compatible command-line client written in Rust."
arch=('x86_64' 'aarch64')
url="https://github.com/rustfs/cli"
license=('Apache-2.0')
conflicts=('rustfs-cli')

source_x86_64=("https://github.com/rustfs/cli/releases/download/v${pkgver}/rustfs-cli-linux-amd64-v${pkgver}.tar.gz")
source_aarch64=("https://github.com/rustfs/cli/releases/download/v${pkgver}/rustfs-cli-linux-arm64-v${pkgver}.tar.gz")

sha256sums_x86_64=('9741028f46f5f5a152da1e3257980e9c7be2714c21b5b14a8bb5ac7d93f882e9')
sha256sums_aarch64=('3b4c38698174ff13844bf4a824230cb2e26930712ac3fb149dcd460934c6367c')

package() {
	cd "${srcdir}"
	install -Dm755 "rc" "${pkgdir}/usr/bin/rc"
}
