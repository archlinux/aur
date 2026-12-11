# Maintainer: Anand Pant

pkgname=foundry-cli-bin
pkgver=0.2.28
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
_sha256='d47f613beb95cab2d3e904f6654f0d4ab9363e727866398ec997eeab5e30af95'

prepare() {
  gh release download "v${pkgver}" \
    --repo shpitdev/foundry-cli \
    --pattern "${_asset}" \
    --dir . --clobber

  echo "${_sha256}  ${_asset}" | sha256sum -c
  tar xzf "${_asset}"
}

package() {
  local prefix="${pkgdir}/usr/lib/foundry-cli"
  install -Dm755 foundry-cli "${prefix}/bin/foundry-cli-go"
  install -Dm755 bin/foundry-cli-ts "${prefix}/bin/foundry-cli-ts"
  cp -R libexec "${prefix}/libexec"
  if [[ -d templates ]]; then
    cp -R templates "${pkgdir}/usr/lib/foundry-cli/"

    if [[ ! -f "${pkgdir}/usr/lib/foundry-cli/templates/README.md" ]]; then
      install -Dm644 /dev/stdin \
        "${pkgdir}/usr/lib/foundry-cli/templates/README.md" <<'EOT'
# templates
EOT
    fi
  fi

  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  if [[ -f NOTICE ]]; then
    install -Dm644 NOTICE "${pkgdir}/usr/share/licenses/${pkgname}/NOTICE"
  fi
  install -Dm644 README.md "${pkgdir}/usr/share/doc/${pkgname}/README.md"

  install -dm755 "${pkgdir}/usr/bin"
  local name
  ln -s ../lib/foundry-cli/bin/foundry-cli-go "${pkgdir}/usr/bin/foundry-cli-go"
  for name in foundry-cli-ts foundry-cli fcli; do
    ln -s ../lib/foundry-cli/bin/foundry-cli-ts "${pkgdir}/usr/bin/${name}"
  done
}
