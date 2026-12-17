# Maintainer: Evelyn <evelyn@kandake.africa>

pkgname=tangled-cli-bin
pkgver=0.1.0
pkgrel=1
pkgdesc='Work with Tangled repositories, issues and pull requests from the terminal (pre-compiled binary)'
arch=('x86_64')
url='https://tangled.org/docs/guides/cli/'
license=('MIT' 'LicenseRef-Tangled-Brand')
depends=()
optdepends=(
  'git: Git repository integration'
  'jujutsu: Jujutsu repository integration'
)
provides=('tangled-cli')
conflicts=('tangled-cli')
options=('!strip')
source=(
  "https://tangled.org/tangled.org/core/tags/cli-v${pkgver}/download/tangled-v${pkgver}-x86_64-linux.tar.gz"
  "${pkgname}-${pkgver}-LICENSE::https://tangled.org/tangled.org/core/raw/cli-v${pkgver}/license"
  "${pkgname}-${pkgver}-LICENSE-BRAND::https://tangled.org/tangled.org/core/raw/cli-v${pkgver}/license-brand"
)
sha256sums=(
  '944590f226f60447f89186feb1c06287eb1460843dacec5753e415081a0edb73'
  '76c4a618ec1b6a184d3786c9e8d24b42e8a5ffacf12d50ee912db1444ba0e6ac'
  'ce59b3ffa49bfe5f56bd4cd52765fdebf0bdd6d2cb7fe8e20bb494472ba32e79'
)

package() {
  local dist="tangled-v${pkgver}-x86_64-linux"

  install -Dm755 "${dist}/bin/tangled" "${pkgdir}/usr/bin/tangled"

  install -Dm644 "${dist}/share/bash-completion/completions/tangled.bash" \
    "${pkgdir}/usr/share/bash-completion/completions/tangled"
  install -Dm644 "${dist}/share/zsh/site-functions/_tangled" \
    "${pkgdir}/usr/share/zsh/site-functions/_tangled"
  install -Dm644 "${dist}/share/fish/vendor_completions.d/tangled.fish" \
    "${pkgdir}/usr/share/fish/vendor_completions.d/tangled.fish"

  install -Dm644 "${dist}/share/man/man1/"*.1.gz -t "${pkgdir}/usr/share/man/man1/"

  install -Dm644 "${pkgname}-${pkgver}-LICENSE" \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 "${pkgname}-${pkgver}-LICENSE-BRAND" \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE-BRAND"
}
