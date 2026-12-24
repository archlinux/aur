# Maintainer: agony <27015 at riseup dot net>

pkgname=diffle-bin
pkgver=0.5.7
pkgrel=1
pkgdesc='Keyboard-first diff viewer with LSP support and GitHub integration (prebuilt)'
arch=('x86_64' 'aarch64')
url='https://github.com/moritzwilksch/diffle'
license=('Apache-2.0')
depends=('glibc' 'libgcc')
makedepends=('patchelf')
optdepends=('github-cli: use the token of gh auth for pull requests'
            'xdg-utils: open the review in the browser')
provides=("diffle=${pkgver}")
conflicts=('diffle')
install=diffle.install
_release="${url}/releases/download/v${pkgver}"
source_x86_64=("diffle-${pkgver}-x86_64.tar.gz::${_release}/diffle-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("diffle-${pkgver}-aarch64.tar.gz::${_release}/diffle-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('6e762501bce07c30ef000e8d51c613bde1403e6eab670d4d5985381f2a0bad73')
sha256sums_aarch64=('e2c8d960def9b85fe6efcca822f8499ed88d1e814cf6c111575c4618979b7c67')

_diffle_env() {
  export HOME="${srcdir}/home"
  export XDG_CONFIG_HOME="${HOME}/.config"
  export XDG_DATA_HOME="${HOME}/.local/share"
  export XDG_CACHE_HOME="${HOME}/.cache"
}

build() {
  _diffle_env
  for shell in bash fish zsh; do
    ./diffle completion --shell "${shell}" > "completion.${shell}"
  done
}

package() {
  install -Dm755 diffle -t "${pkgdir}/usr/bin"
  patchelf --remove-rpath "${pkgdir}/usr/bin/diffle"
  install -Dm644 completion.bash "${pkgdir}/usr/share/bash-completion/completions/diffle"
  install -Dm644 completion.fish "${pkgdir}/usr/share/fish/vendor_completions.d/diffle.fish"
  install -Dm644 completion.zsh "${pkgdir}/usr/share/zsh/site-functions/_diffle"
}
