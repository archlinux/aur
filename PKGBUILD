# Maintainer: Myle <contact@myleapp.fr>
# Written by the release workflow of github.com/myleapp/api (packaging/aur/PKGBUILD.in): do not edit here.
pkgname=myle-bin
pkgver=0.3.0
pkgrel=1
pkgdesc="Command-line tool for the Myle API"
arch=('x86_64' 'aarch64')
url="https://developers.myleapp.fr/en/guides/cli"
license=('Apache-2.0')
provides=('myle')
conflicts=('myle')
options=('!strip' '!debug')
source_x86_64=("https://github.com/myleapp/api/releases/download/v${pkgver}/myle-${pkgver}-x86_64-unknown-linux-musl.tar.gz")
source_aarch64=("https://github.com/myleapp/api/releases/download/v${pkgver}/myle-${pkgver}-aarch64-unknown-linux-musl.tar.gz")
sha256sums_x86_64=('bb011cad7e65867ed8b1b76ad0880bd2ff24c85e49b13050c12f395b5e16e2d9')
sha256sums_aarch64=('186833f587bbec0404b32b51d5776d7dc6f1085d573a323f03d4ee94df151dac')

package() {
  install -Dm755 myle "${pkgdir}/usr/bin/myle"
  install -Dm644 completions/myle.bash "${pkgdir}/usr/share/bash-completion/completions/myle"
  install -Dm644 completions/_myle "${pkgdir}/usr/share/zsh/site-functions/_myle"
  install -Dm644 completions/myle.fish "${pkgdir}/usr/share/fish/vendor_completions.d/myle.fish"
  if [ -f man/myle.1 ]; then
    install -Dm644 man/myle.1 "${pkgdir}/usr/share/man/man1/myle.1"
  fi
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 README.md "${pkgdir}/usr/share/doc/${pkgname}/README.md"
}
