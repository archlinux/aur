# Maintainer: Myle <contact@myleapp.fr>
# Written by the release workflow of github.com/myleapp/api (packaging/aur/PKGBUILD.in): do not edit here.
pkgname=myle-bin
pkgver=0.2.0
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
sha256sums_x86_64=('097e398962f83c08a0af39e2f6859ee882ad70a50833605ce7c4acb5d3e52030')
sha256sums_aarch64=('3738e5a099c333447438f086269122db6ce09dbd91772357bbda06b8414f331d')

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
