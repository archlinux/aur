# Maintainer: agony <27015 at riseup dot net>

pkgname=ryl-bin
pkgver=0.31.0
pkgrel=1
pkgdesc='Fast YAML linter and formatter (prebuilt)'
arch=('x86_64' 'aarch64' 'armv7h' 'powerpc64le')
url='https://github.com/owenlamont/ryl'
license=('MIT OR Apache-2.0')
depends=('glibc' 'libgcc')
provides=("ryl=${pkgver}")
conflicts=('ryl')
_release="${url}/releases/download/v${pkgver}"
source_x86_64=("ryl-${pkgver}-x86_64.tar.gz::${_release}/ryl-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("ryl-${pkgver}-aarch64.tar.gz::${_release}/ryl-aarch64-unknown-linux-gnu.tar.gz")
source_armv7h=("ryl-${pkgver}-armv7h.tar.gz::${_release}/ryl-armv7-unknown-linux-gnueabihf.tar.gz")
source_powerpc64le=("ryl-${pkgver}-powerpc64le.tar.gz::${_release}/ryl-powerpc64le-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('0f6e5cb32b8845d705c2da50daee3a635d4ca4229c647ca885dfb13239e92565')
sha256sums_aarch64=('60b46271bda6eb040bdaccf09932810d31cf057e305dd71e2a6c5f9122aa55f8')
sha256sums_armv7h=('30de1513e35999f75aa6d68932365ecaa02ca607c6792a2e2b2a289a52784b92')
sha256sums_powerpc64le=('f8fec95ce27d735021166e1eae93a6c86f4d3d6c1d667aacf6412d56eebece14')

build() {
  for shell in bash fish zsh; do
    ./ryl --generate-completions "${shell}" > "completion.${shell}"
  done
}

package() {
  install -Dm755 ryl -t "${pkgdir}/usr/bin"
  install -Dm644 completion.bash "${pkgdir}/usr/share/bash-completion/completions/ryl"
  install -Dm644 completion.fish "${pkgdir}/usr/share/fish/vendor_completions.d/ryl.fish"
  install -Dm644 completion.zsh "${pkgdir}/usr/share/zsh/site-functions/_ryl"
  install -Dm644 LICENSE -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 ryl-yaml-parser/LICENSE -t "${pkgdir}/usr/share/licenses/${pkgname}/ryl-yaml-parser"
  install -Dm644 ryl-yaml-parser/.licenses/* -t "${pkgdir}/usr/share/licenses/${pkgname}/ryl-yaml-parser/.licenses"
}
