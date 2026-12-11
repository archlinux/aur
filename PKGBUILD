# Maintainer: vbopk9x3 <vbopk9x3@4wrd.cc>
pkgname=pangolin-bin
pkgver=0.24.2
pkgrel=1
pkgdesc="Pangolin Client - Secure reverse proxy and tunnel (Binary version)"
arch=('x86_64' 'aarch64' 'armv7h' 'armv6h' 'riscv64')
url="https://github.com/fosrl/cli"
license=('AGPL-3.0-or-later')
provides=('pangolin')
conflicts=('pangolin')
install=pangolin-bin.install

source_x86_64=("pangolin-${pkgver}::https://github.com/fosrl/cli/releases/download/${pkgver}/pangolin-cli_linux_amd64")
source_aarch64=("pangolin-${pkgver}::https://github.com/fosrl/cli/releases/download/${pkgver}/pangolin-cli_linux_arm64")
source_armv7h=("pangolin-${pkgver}::https://github.com/fosrl/cli/releases/download/${pkgver}/pangolin-cli_linux_arm32")
source_armv6h=("pangolin-${pkgver}::https://github.com/fosrl/cli/releases/download/${pkgver}/pangolin-cli_linux_arm32v6")
source_riscv64=("pangolin-${pkgver}::https://github.com/fosrl/cli/releases/download/${pkgver}/pangolin-cli_linux_riscv64")


# SHA256 Checksums (Generate these using 'updpkgsums')
sha256sums_x86_64=('725858fc9365d0e2a8ba539a40a267927d45f9b4bdbd5d8e4c46f16c451af8de')
sha256sums_aarch64=('891905a03b618677fef79ec8a829332d5f96a0d65a67b1e3a32a67435099a084')
sha256sums_armv7h=('a86f47ab5800fc9a2dab0811a30f136431cc9f1652b7c8c32b85ca42351efc57')
sha256sums_armv6h=('b1f721dd0d7e463f22915bf0f45556255c864ba6854c672a9671b544f219d99e')
sha256sums_riscv64=('e9ba9e3f59c5be71da2c049bfb3dbaf1bb9c2a6282a09bd9b6cf1e5560ccc30b')

package() {
    # Install the binary to /usr/bin and set executable permissions
    install -Dm755 "${srcdir}/pangolin-${pkgver}" "${pkgdir}/usr/bin/pangolin"
}
