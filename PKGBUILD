# Maintainer: Javier Tia <floss@jetm.me>
_pkgauthor=expert-lsp
_pkgname=expert
pkgname=expert-lsp-bin
pkgver=0.2.7
pkgrel=1
pkgdesc='Official Elixir language server (release binary)'
arch=('x86_64' 'aarch64')
url="https://github.com/${_pkgauthor}/${_pkgname}"
license=('Apache-2.0')
# Static executable, so nothing to link against. The project node Expert starts
# runs on the host Erlang and Elixir, which is what optdepends names.
optdepends=('elixir: compiles the project Expert indexes'
            'erlang-sasl: Expert project nodes fail to start without it')
provides=('expert')
conflicts=('expert' 'expert-git')
# makepkg's strip rewrites ELF headers of the upstream binary, so the installed file would no
# longer match the checksum this package pins.
options=('!strip')
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/${_pkgauthor}/${_pkgname}/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64::${url}/releases/download/v${pkgver}/expert_linux_amd64")
source_aarch64=("${pkgname}-${pkgver}-aarch64::${url}/releases/download/v${pkgver}/expert_linux_arm64")
sha256sums=('a6cba85bc92e0cff7a450b1d873c0eaa2e9fc96bf472df0247a26bec77bf3ff9')
sha256sums_x86_64=('67e0af6ceea6209055538db24b936c6e8dc18b21cc81756ac403bbd5c8708d70')
sha256sums_aarch64=('e44b4ba88e6aea1c044c3fbee095cecf0219f579b5b5f82f4dc5ee341c77d462')

package() {
  cd "${srcdir}" || exit

  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/${_pkgname}"
  install -Dm644 "${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}

# vim:set ft=PKGBUILD ts=2 sw=2 et:
