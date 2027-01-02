# Maintainer: agony <27015 at riseup dot net>

pkgname=ryl-bin
pkgver=0.32.0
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
sha256sums_x86_64=('5310f1f460c0ab800c53ece826ba29c93954d0a9f28e73d3ff33c2724431fa1a')
sha256sums_aarch64=('2a495ff36e9674112a52f60c87ebb9741d61cf67de8aa0f25819a02a7e59bbad')
sha256sums_armv7h=('a9fd948433d75340cc4b40c9f75bd56a04b3af4825c5121e2c6d87935209eaf1')
sha256sums_powerpc64le=('946d640780263a2c0fb31a12cd5ccd6b95acf96ef1e1dd68040b3b630a3b0275')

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
