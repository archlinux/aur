# Maintainer: agony <27015 at riseup dot net>

pkgname=arcane-cli-bin
pkgver=3.3.1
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
sha256sums_x86_64=('616131f04ebe09b2fef0c67ea93c887a3f682c59f80698bbdb168e11266410ca')
sha256sums_aarch64=('540693082401e5554d169813a94dd364c7510d527a774064c218f71650b9be82')
sha256sums_armv7h=('71cf37f2c8192c9d3aea97dd7b7af4803a87dba0a00ef6d19ad17207a33d5ddd')
sha256sums_riscv64=('18d0ee85bad1953db43613a99c4ce28f71d8e8a27c4923c401176dea04ee34ef')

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
