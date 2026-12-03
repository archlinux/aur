# Maintainer: agony <27015 at riseup dot net>

pkgname=2ms-bin
pkgver=5.5.0
pkgrel=1
pkgdesc='Finds secrets in files and on systems like CMS, chats and git (prebuilt)'
arch=('x86_64' 'aarch64')
url='https://github.com/checkmarx/2ms'
license=('Apache-2.0')
optdepends=('git: scan git repositories')
provides=("2ms=${pkgver}")
conflicts=('2ms')
_release="${url}/releases/download/v${pkgver}"
source_x86_64=("2ms-${pkgver}-linux-amd64.zip::${_release}/linux-amd64.zip")
source_aarch64=("2ms-${pkgver}-linux-arm64.zip::${_release}/linux-arm64.zip")
sha256sums_x86_64=('68d435c447f7cb1b74b40251adf24fc5953e1b45537a0be9b8162f540c19a93b')
sha256sums_aarch64=('049903900f3c9b38967686444a13040be6f04b95839a7aff00a2f1e70d82d277')

build() {
  install -Dm755 2ms -t bin
  for shell in bash fish zsh; do
    bin/2ms completion "${shell}" > "completion.${shell}"
  done
}

package() {
  install -Dm755 bin/2ms -t "${pkgdir}/usr/bin"
  install -Dm644 completion.bash "${pkgdir}/usr/share/bash-completion/completions/2ms"
  install -Dm644 completion.fish "${pkgdir}/usr/share/fish/vendor_completions.d/2ms.fish"
  install -Dm644 completion.zsh "${pkgdir}/usr/share/zsh/site-functions/_2ms"
}
