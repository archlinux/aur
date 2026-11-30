# Maintainer: agony <27015 at riseup dot net>

pkgname=2ms-bin
pkgver=5.4.0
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
sha256sums_x86_64=('5c8a94a53cd6f811b85e19f7d2ceae555355813e954b6ae5697d579ba92319dc')
sha256sums_aarch64=('f6e05ef1406181354d08e8732f18dd6d43928d4a5d0c47a9451e0ef92e766580')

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
