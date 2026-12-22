# Maintainer: agony <27015 at riseup dot net>

pkgname=deja-vu-bin
pkgver=0.26.2
pkgrel=1
pkgdesc='Shared local memory, cross-agent handoff and code recovery for coding agents (prebuilt)'
arch=('x86_64' 'aarch64')
url='https://github.com/vshulcz/deja-vu'
license=('MIT')
provides=("deja-vu=${pkgver}")
conflicts=('deja-vu' 'deja')
_release="${url}/releases/download/v${pkgver}"
source_x86_64=("${_release}/deja-vu_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${_release}/deja-vu_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('e177daac3c311cd183ee131a4a0d5f5fa8987d4d503b19f9ba2c50c209bf21ce')
sha256sums_aarch64=('4035a8c8d456507f63fd1051e3d3fb00267e544b249e3d6e7a262392abe94d12')

build() {
  for shell in bash fish zsh; do
    ./deja completion "${shell}" > "completion.${shell}"
  done
}

package() {
  install -Dm755 deja -t "${pkgdir}/usr/bin"
  install -Dm644 completion.bash "${pkgdir}/usr/share/bash-completion/completions/deja"
  install -Dm644 completion.fish "${pkgdir}/usr/share/fish/vendor_completions.d/deja.fish"
  install -Dm644 completion.zsh "${pkgdir}/usr/share/zsh/site-functions/_deja"
  install -Dm644 LICENSE -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
