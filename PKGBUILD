# Maintainer: agony <27015 at riseup dot net>

pkgname=arcane-cli-bin
pkgver=3.5.0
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
sha256sums_x86_64=('91065712d1a0c847b509f5f69735d0e7c9ea8b828d40118fb815905df1ad9f95')
sha256sums_aarch64=('56a61104abb42714171b1e0ffb177e58dfbb5cb3f1bb246f8185a09e88b700be')
sha256sums_armv7h=('e224342f0f918469e5e7eba164fa18b1b07cd211f95062318f010d6d8c1c37a2')
sha256sums_riscv64=('06ce2117f4f24e951c76f72017dba53316ad4b6776793e98eb5ef358fd96b657')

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
