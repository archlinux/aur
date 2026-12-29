# Maintainer: Sebastien Rousseau <sebastienrousseau@users.noreply.github.com>
#
# AUR PKGBUILD for the `dot` CLI from
# https://github.com/sebastienrousseau/dotfiles
#
# This file is a template and does not build as it is: no archive has the
# checksum below, so makepkg stops. For each release `release-distribute-aur.yml`
# runs `tools/ci/render-route.sh aur`, which sets `pkgver` and `sha256sums` from
# dot-<version>.tar.gz, and pushes the result to the AUR.
#
# The package builds that release archive, not the git head, so the
# `-git` suffix is a misnomer kept because the AUR repo carries it
# (docs/operations/RELEASE_PIPELINE.md, Known caveats).
#
# Publication target: aur.archlinux.org/packages/dot-cli-git

pkgname=dot-cli-git
pkgver=0.2.580
pkgrel=1
pkgdesc='Declarative dotfiles CLI for macOS, Linux, WSL, and PowerShell'
arch=('any')
url='https://github.com/sebastienrousseau/dotfiles'
license=('Apache-2.0 OR MIT')
depends=('bash' 'chezmoi' 'git' 'curl' 'python')
optdepends=(
  'gum: gorgeous tables and prompts in dot commands'
  'jq: JSON-mode output for every dot command'
  'starship: themed shell prompt integration'
  'fzf: fuzzy interactive selection'
)
makedepends=('make')
provides=('dot' 'dotfiles')
conflicts=('dot' 'dotfiles')
source=("dot-${pkgver}.tar.gz::${url}/releases/download/v${pkgver}/dot-${pkgver}.tar.gz")
sha256sums=('8e80a48c80c0c3725398772ec3815c95f91092b7b109b5551315526f08479185')

package() {
  cd "${srcdir}/dot-${pkgver}" || return 1
  # The archive's own install contract: the CLI tree under
  # /usr/lib/dotfiles, /usr/bin/dot linked to it, man page, completions.
  make install PREFIX=/usr DESTDIR="${pkgdir}"
  local f
  for f in LICENSE-APACHE LICENSE-MIT; do
    install -Dm644 "$f" "${pkgdir}/usr/share/licenses/${pkgname}/$f"
  done
}
