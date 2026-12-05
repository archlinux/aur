# Maintainer: agony <27015 at riseup dot net>

pkgname=greenmask-bin
pkgver=0.3.0
pkgrel=1
pkgdesc='PostgreSQL dump, anonymization and restore tool (prebuilt)'
arch=('x86_64' 'aarch64' 'armv7h' 'armv6h' 'riscv64' 'powerpc64le')
url='https://github.com/GreenmaskIO/greenmask'
license=('Apache-2.0')
depends=('postgresql-libs')
provides=("greenmask=${pkgver}")
conflicts=('greenmask')
_release="${url}/releases/download/v${pkgver}"
source_x86_64=("greenmask-${pkgver}-amd64.tar.gz::${_release}/greenmask-linux-amd64.tar.gz")
source_aarch64=("greenmask-${pkgver}-arm64.tar.gz::${_release}/greenmask-linux-arm64.tar.gz")
source_armv7h=("greenmask-${pkgver}-armv7.tar.gz::${_release}/greenmask-linux-armv7.tar.gz")
source_armv6h=("greenmask-${pkgver}-armv6.tar.gz::${_release}/greenmask-linux-armv6.tar.gz")
source_riscv64=("greenmask-${pkgver}-riscv64.tar.gz::${_release}/greenmask-linux-riscv64.tar.gz")
source_powerpc64le=("greenmask-${pkgver}-ppc64le.tar.gz::${_release}/greenmask-linux-ppc64le.tar.gz")
sha256sums_x86_64=('41d7773d886643a9310d44339d6c264ae1c6d6d779537362af5c057c40315a34')
sha256sums_aarch64=('7ea020214b4cddf6c11a5e558fc3a2bd4a651cd644d68ddb56e0b459635c8166')
sha256sums_armv7h=('09418a1625bde0bd83954bd9b1bd2d1fedfa138786c7e730d2cf2b11a423c92e')
sha256sums_armv6h=('e3bd1e2bd6690ea6a465696c4e4ca3cc618a72a0c5624f87000f61ab40f89e16')
sha256sums_riscv64=('3e41216213888c002ba82a6723703a4ea1962c71f228158ba4ce98fa6e5d8cb9')
sha256sums_powerpc64le=('7010e4ddd0ff87c2e562a70456ce21c73d6907f798c49809906164a459b8953c')

build() {
  for shell in bash fish zsh; do
    ./greenmask completion "${shell}" > "completion.${shell}"
  done
}

package() {
  install -Dm755 greenmask -t "${pkgdir}/usr/bin"
  install -Dm644 completion.bash "${pkgdir}/usr/share/bash-completion/completions/greenmask"
  install -Dm644 completion.fish "${pkgdir}/usr/share/fish/vendor_completions.d/greenmask.fish"
  install -Dm644 completion.zsh "${pkgdir}/usr/share/zsh/site-functions/_greenmask"
}
