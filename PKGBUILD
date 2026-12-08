# Maintainer: agony <27015 at riseup dot net>

pkgname=greenmask-bin
pkgver=0.3.1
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
sha256sums_x86_64=('d19d48adb5c217a2d1b60a1cf09b6a92b04e431a67f27a043ef41cc5e25d685c')
sha256sums_aarch64=('388378c698bbc99f3ec55edecdef1492eb9f7b60d603233f6a18090d1fef4a4f')
sha256sums_armv7h=('482809ad08eeb437d9135e7dcdca38d6199b932f545a50cacbf28e463b6403d3')
sha256sums_armv6h=('f66e80d0c61f3419d9af35384c4b7c821fe86081cafec5c3d3804418b7011183')
sha256sums_riscv64=('43951e99fff577e38a48149a296df3172914b2e55164af3d64ed711eb9b81afd')
sha256sums_powerpc64le=('105b72486126490f11fa3f8b1b5322c3a524e5e64f10a515c5c94fe04dc4f611')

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
