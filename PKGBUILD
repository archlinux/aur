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
source=(
  "${_pkgname}::git+${url}.git#branch=master"
  "arch-makefile.patch"
  "bcache-status-shebang.patch"
  "dracut-export-cached.patch"
  "initcpio-export-cached-deps.patch"
)
b2sums=('SKIP'
        '122053a30a25cbd4b5f591e61ea60bf76fd43bca07e530ca2d3ff92f23b13f5a30dfd0a4d369f82e92211b5649ebe55d14b7bb1f6c16de87598e24e910e6df40'
        '2d2ade91fe132252ac006fd5becaf1025c77baeebe3627050db7a77c83935e1eda0db5c9c518f84ac7c9b296821f15c906ebba4bcd8bfb8e2184cc8c3da01fbc'
        '18275370963a0513829e615b836c8eb79edc9ffc836c175db6f3a50f20567e187906f309056264986a73591114ead1287c314892ccfb8e5b950361f802b3b7b3'
        '32f604c8f3cfad8237e130bfea33136b4f31e6d6894c980bcf147a0cc0a9c3986384ef751583c9602025b464cc8c9ebb48543cb71dde6e0d5ae4c47986bbd585')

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
