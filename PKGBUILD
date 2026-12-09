# Maintainer: agony <27015 at riseup dot net>

pkgname=gator-bin
pkgver=3.24.0
pkgrel=1
pkgdesc='Suite of authorship tools for Gatekeeper policies (prebuilt)'
arch=('x86_64' 'aarch64')
url='https://github.com/open-policy-agent/gatekeeper'
license=('Apache-2.0')
provides=("gator=${pkgver}")
conflicts=('gator')
_release="${url}/releases/download/v${pkgver}"
source=("gator-${pkgver}-NOTICE::https://raw.githubusercontent.com/open-policy-agent/gatekeeper/v${pkgver}/NOTICE")
source_x86_64=("${_release}/gator-v${pkgver}-linux-amd64.tar.gz")
source_aarch64=("${_release}/gator-v${pkgver}-linux-arm64.tar.gz")
sha256sums=('7d4302ff15270639b7f8d25e9dbfb988b6d4075a36d0e47fdb0d4a91661b18d7')
sha256sums_x86_64=('64d7400649d2d48bcd31943ac9d050cdefd83eb128dadbe76e9595e9eada18f9')
sha256sums_aarch64=('028127791093cc8d9b1bb70fd36f9fc4a410805a5dcd16f92c265dedbcc4b22a')

build() {
  for shell in bash fish zsh; do
    ./gator completion "${shell}" > "completion.${shell}"
  done
}

package() {
  install -Dm755 gator -t "${pkgdir}/usr/bin"
  install -Dm644 completion.bash "${pkgdir}/usr/share/bash-completion/completions/gator"
  install -Dm644 completion.fish "${pkgdir}/usr/share/fish/vendor_completions.d/gator.fish"
  install -Dm644 completion.zsh "${pkgdir}/usr/share/zsh/site-functions/_gator"
  install -Dm644 "gator-${pkgver}-NOTICE" "${pkgdir}/usr/share/licenses/${pkgname}/NOTICE"
}
