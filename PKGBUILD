# Maintainer: Anand Pant

pkgname=foundry-cli-bin
pkgver=0.3.0
pkgrel=1
pkgdesc="Foundry DevOps automation CLI"
arch=('x86_64')
url="https://github.com/shpitdev/foundry-cli"
license=('LicenseRef-proprietary')
install="${pkgname}.install"
depends=('nodejs>=24.15.0')
makedepends=('github-cli')
options=('!strip' '!debug')
provides=('foundry-cli')
conflicts=('foundry-cli')

_asset="foundry-cli_${pkgver}_linux_amd64.tar.gz"
_sha256='88e228cf4725886ee350274fad7c3db0360cea6874b3b6440ca5e861ac9b3534'

prepare() {
  gh release download "v${pkgver}" \
    --repo shpitdev/foundry-cli \
    --pattern "${_asset}" \
    --dir . --clobber

  echo "${_sha256}  ${_asset}" | sha256sum -c
  tar xzf "${_asset}" LICENSE README.md bin/foundry-cli-ts libexec/cli-ts
}

package() {
  local prefix="${pkgdir}/usr/lib/foundry-cli"
  install -Dm755 bin/foundry-cli-ts "${prefix}/bin/foundry-cli-ts"
  install -dm755 "${prefix}/libexec"
  cp -R libexec/cli-ts "${prefix}/libexec/cli-ts"

  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 README.md "${pkgdir}/usr/share/doc/${pkgname}/README.md"

  install -dm755 "${pkgdir}/usr/bin"
  local name
  for name in foundry-cli-ts foundry-cli fcli; do
    ln -s ../lib/foundry-cli/bin/foundry-cli-ts "${pkgdir}/usr/bin/${name}"
  done
}
