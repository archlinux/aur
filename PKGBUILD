# Maintainer: agony <27015 at riseup dot net>

pkgname=arcane-cli-bin
pkgver=3.5.1
pkgrel=1
pkgdesc='Official command line interface for Arcane, modern Docker management (prebuilt)'
arch=('x86_64' 'aarch64' 'armv7h' 'riscv64')
url='https://github.com/getarcaneapp/arcane'
license=('BSD-3-Clause')
provides=("arcane-cli=${pkgver}")
conflicts=('arcane-cli')
_release="${url}/releases/download/v${pkgver}"
source_x86_64=("arcane-cli-${pkgver}-x86_64.tar.gz::${_release}/arcane-cli_linux_amd64.tar.gz")
source_aarch64=("arcane-cli-${pkgver}-aarch64.tar.gz::${_release}/arcane-cli_linux_arm64.tar.gz")
source_armv7h=("arcane-cli-${pkgver}-armv7h.tar.gz::${_release}/arcane-cli_linux_armv7.tar.gz")
source_riscv64=("arcane-cli-${pkgver}-riscv64.tar.gz::${_release}/arcane-cli_linux_riscv64.tar.gz")
sha256sums_x86_64=('52615b995a4b26a9d755e7efdd0024adc27443b656aa422695715d2d4f8e2a15')
sha256sums_aarch64=('c5229f88535dcb2c63c97c06b59764a628752719a6d0093a1147112ab7e5301e')
sha256sums_armv7h=('5925423b8927673d220e24fe5931d3806e44ee53f7c09a09bb4cdbcf1cb08d3a')
sha256sums_riscv64=('24907bcde1726eb79c0397cee76b270178e4db6f2d0d4d43d90c542e5f35b064')

build() {
  for shell in bash fish zsh; do
    ./arcane-cli completion "${shell}" > "completion.${shell}"
  done
}

package() {
  install -Dm755 arcane-cli -t "${pkgdir}/usr/bin"
  install -Dm644 completion.bash "${pkgdir}/usr/share/bash-completion/completions/arcane-cli"
  install -Dm644 completion.fish "${pkgdir}/usr/share/fish/vendor_completions.d/arcane-cli.fish"
  install -Dm644 completion.zsh "${pkgdir}/usr/share/zsh/site-functions/_arcane-cli"
  install -Dm644 LICENSE -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
