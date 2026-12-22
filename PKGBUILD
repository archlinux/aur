# Maintainer: agony <27015 at riseup dot net>

pkgname=lisette-bin
pkgver=0.13.2
pkgrel=1
pkgdesc='Little language inspired by Rust that compiles to Go (prebuilt)'
arch=('x86_64' 'aarch64')
url='https://github.com/ivov/lisette'
license=('MIT')
depends=('go')
optdepends=('git: create a repository in new projects')
provides=("lisette=${pkgver}")
conflicts=('lisette')
_release="${url}/releases/download/lisette-v${pkgver}"
source_x86_64=("lisette-${pkgver}-x86_64.tar.xz::${_release}/lisette-x86_64-unknown-linux-musl.tar.xz")
source_aarch64=("lisette-${pkgver}-aarch64.tar.xz::${_release}/lisette-aarch64-unknown-linux-musl.tar.xz")
sha256sums_x86_64=('b0dab56576addde7f0d1839b72155ea3b11a911d6ec6e6c869d20b8e7c843e05')
sha256sums_aarch64=('33e7c4a1e97f697e0b35ecfae49cce8c3f23ebe51324b438ab97ea3fe773b76e')

build() {
  cd "lisette-${CARCH}-unknown-linux-musl"
  for shell in bash fish zsh; do
    ./lis complete "${shell}" > "completion.${shell}"
  done
}

package() {
  cd "lisette-${CARCH}-unknown-linux-musl"
  install -Dm755 lis -t "${pkgdir}/usr/bin"
  install -Dm644 completion.bash "${pkgdir}/usr/share/bash-completion/completions/lis"
  install -Dm644 completion.fish "${pkgdir}/usr/share/fish/vendor_completions.d/lis.fish"
  install -Dm644 completion.zsh "${pkgdir}/usr/share/zsh/site-functions/_lis"
  install -Dm644 README.md CHANGELOG.md -t "${pkgdir}/usr/share/doc/${pkgname}"
  install -Dm644 LICENSE -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
