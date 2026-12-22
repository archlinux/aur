# Maintainer: Tom Hale <tom at hale dot ee>
# shellcheck shell=bash disable=SC2034,SC2154,SC2164  # var unused / var not assigned / cd without || exit
# Contributor: TankMissile <alecfeldman@disroot.org>
# Contributor: kpcyrd <git@rxv.cc>
# Contributor: Justin Dray <justin@dray.be>
# Contributor: Mikeserv
# Contributor: bobpaul <boohbah@gmail.com>

pkgname=bcache-tools-colyli-git
_pkgname=bcache-tools
_repo=colyli/bcache-tools
pkgver=1.1.r38.g506da7a
pkgrel=1
pkgdesc="Userspace tools for bcache, tracking Coly Li's upstream master (Git version)"
arch=('x86_64')
url="https://git.kernel.org/pub/scm/linux/kernel/git/${_repo}"
license=('GPL-2.0-only')
depends=('util-linux-libs' 'python' 'gawk')
makedepends=('git')
optdepends=(
  'mkinitcpio: mkinitcpio initramfs integration'
  'dracut: dracut initramfs integration'
)
provides=("${_pkgname}=${pkgver}")
conflicts=("${_pkgname}" "${_pkgname}-git")
install=${pkgname}.install
source=(
  "${_pkgname}::git+${url}.git#branch=master"
  "arch-makefile.patch"
  "bcache-status-shebang.patch"
  "dracut-export-cached.patch"
  "initcpio-export-cached-deps.patch"
)
b2sums=('SKIP'
        '32dbefdcf0f66c2e0696f2ac05fd48dd46e741475d77f1cd5824000856fb70ca42e38e2fd6d184b513e63c59cb0f7439d5a36c61522d3066afcab864da148117'
        'b46144de957c4ad8c0e1a80c45c8eae744028481f19d3c9ff3b4e8a964a45a2a18b47c4e699b5a2e51ae671925742d982885afe1cd4e1fc4a4c39c3724d7ced0'
        '3184388bc492f0d88e4631e1bbccb95bb478d4ba2e31a77c8b30f80dc172304c9d81b5bcf4dfdc6a46ebf6416298e8f69230ca942fd580179a1c717d289f9850'
        'b570b65f2b47f85db99219ba257587006b3a9a27606f0010ddf809fdf1fb7912a8a6649ee86d8cec68b27a5aaca7732a2d83c7b1eb947c39f19221ad3aa09f39')

pkgver() {
  cd "${srcdir}/${_pkgname}" || exit

  local _ver
  _ver=$(git describe --tags --long --abbrev=7 --match 'bcache-tools-*') || return

  # bcache-tools-1.1-38-g506da7a -> 1.1.r38.g506da7a
  _ver=${_ver#bcache-tools-}
  _ver=${_ver/-/.r}
  printf '%s\n' "${_ver//-/.}"
}

prepare() {
  cd "${srcdir}/${_pkgname}" || exit

  patch -Np1 < "${srcdir}/arch-makefile.patch"
  patch -Np1 < "${srcdir}/bcache-status-shebang.patch"
  patch -Np1 < "${srcdir}/dracut-export-cached.patch"
  patch -Np1 < "${srcdir}/initcpio-export-cached-deps.patch"
}

build() {
  cd "${srcdir}/${_pkgname}" || exit

  # Gentoo: large-file support, particularly on 32-bit systems.
  export CPPFLAGS="${CPPFLAGS:+${CPPFLAGS} }-D_FILE_OFFSET_BITS=64"

  make -s
}

check() {
  cd "${srcdir}/${_pkgname}" || exit

  # Non-destructive smoke tests: no block devices are touched.
  # Note: `bcache version` cannot be used here: bcache.c refuses to
  # run any subcommand at all for non-root users.
  local _bin
  for _bin in bcache make-bcache probe-bcache bcache-super-show bcache-register; do
    test -x "${_bin}"
  done
  ./bcache-status --help >/dev/null
  python -m py_compile bcache-status
  rm -rf __pycache__
  bash -n initcpio/install
  bash -n dracut/module-setup.sh
  sh -n bcache-export-cached
}

package() {
  cd "${srcdir}/${_pkgname}" || exit

  # Upstream's install target needs these directories to exist.
  install -d \
    "${pkgdir}/usr/bin" \
    "${pkgdir}/usr/lib/udev/rules.d" \
    "${pkgdir}/usr/share/man/man8"

  make -s \
    DESTDIR="${pkgdir:?}" \
    PREFIX=/usr \
    UDEVLIBDIR=/usr/lib/udev \
    DRACUTLIBDIR=/usr/lib/dracut \
    install >/dev/null

  install -Dm644 COPYING "${pkgdir}/usr/share/licenses/${pkgname}/COPYING"
  install -Dm644 README "${pkgdir}/usr/share/doc/${pkgname}/README"

  # Guard against upstream install-list regressions (the old AUR bug
  # that dropped bcache from the install target).
  local _exec
  for _exec in bcache bcache-status bcache-super-show make-bcache; do
    if [[ ! -x "${pkgdir}/usr/bin/${_exec}" ]]; then
      printf 'ERROR: missing executable: %s\n' "${_exec}" >&2
      return 1
    fi
  done
}

# vim:set ts=2 sw=2 et ft=PKGBUILD:
