# Maintainer: czyt <czytcn@gmail.com>

pkgname=lig-bin
pkgver=1.4.12
pkgrel=1
pkgdesc="Fig-style IDE autocomplete for your terminal: subcommands, options, branches and paths in a popup (zsh, bash, fish)"
arch=('x86_64' 'aarch64')
url="https://github.com/KevenGoncalves/lig"
license=('MIT')
# The published binaries are static (musl/glibc-free) Rust builds: nothing is
# linked at run time, so the package needs no libraries of its own.
optdepends=(
  'curl: package search on npm, crates.io, Docker Hub, PyPI, Snap and Flathub'
  'ttf-nerd-fonts-symbols: icons in the suggestion popup (any Nerd Font works)'
)
provides=('lig')
conflicts=('lig' 'lig-git')
# The popup only turns on after `lig install` has touched the user's shell
# configuration, which a package install must not do on the user's behalf.
install=lig-bin.install
options=('!strip' '!debug')

_deb_x86_64="lig_${pkgver}_amd64.deb"
_deb_aarch64="lig_${pkgver}_arm64.deb"
source_x86_64=("${_deb_x86_64}::https://github.com/KevenGoncalves/lig/releases/download/v${pkgver}/${_deb_x86_64}")
source_aarch64=("${_deb_aarch64}::https://github.com/KevenGoncalves/lig/releases/download/v${pkgver}/${_deb_aarch64}")
noextract=("${_deb_x86_64}" "${_deb_aarch64}")
sha256sums_x86_64=('91ecca4c68815672aa1a65a03643e51d76b2b1a155aa3676aa302d932dd1e6df')
sha256sums_aarch64=('86d8e7c4c1a6b56ea22451c7bfd62f4254b428f2ba53a0dcaa1ef071bed632e8')

package() {
  local deb_var="_deb_${CARCH}"
  local deb="${!deb_var}"
  local data_archive

  # 1.3.0 uses data.tar.gz and older builds have used other compressions, so
  # look the member up instead of assuming one.
  data_archive="$(bsdtar -tf "${srcdir}/${deb}" | sed -n '/^data\.tar\./{p;q;}')"
  if [[ -z "${data_archive}" ]]; then
    echo "Could not find data.tar.* in ${deb}" >&2
    return 1
  fi

  bsdtar -xOf "${srcdir}/${deb}" "${data_archive}" |
    bsdtar --no-same-owner -xf - -C "${pkgdir}"

  # Keep the README (it documents `lig install`), and take the Debian
  # copyright file, which is the MIT text, as the licence file.
  install -Dm644 "${pkgdir}/usr/share/doc/lig/README.md" \
    "${pkgdir}/usr/share/doc/${pkgname}/README.md"
  install -Dm644 "${pkgdir}/usr/share/doc/lig/copyright" \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  rm -rf "${pkgdir}/usr/share/doc/lig"
}
