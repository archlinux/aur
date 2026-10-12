# Maintainer: Donald Carr <sirspudd at gmail dot com>

pkgname=chromium-clang-bin
pkgrel=1
pkgdesc="Chromium's prebuilt Clang/LLVM toolchain"
arch=('x86_64')
url="https://chromium.googlesource.com/chromium/src"
license=('Apache-2.0 WITH LLVM-exception')
depends=('glibc' 'gcc-libs')
makedepends=('curl')
provides=('chromium-clang')
options=('!strip' '!debug')

_update_url="https://raw.githubusercontent.com/chromium/chromium/main/tools/clang/scripts/update.py"

# Retrieve the version information from Chromium.
_update_script=$(curl -fsSL "${_update_url}") || return 1

_revision=$(sed -n \
  "s/^CLANG_REVISION = '\([^']*\)'.*/\1/p" \
  <<< "${_update_script}")

_subrevision=$(sed -n \
  's/^CLANG_SUB_REVISION = \([0-9]*\).*/\1/p' \
  <<< "${_update_script}")

_release=$(sed -n \
  "s/^RELEASE_VERSION = '\([^']*\)'.*/\1/p" \
  <<< "${_update_script}")

if [[ -z "${_revision}" ||
      -z "${_subrevision}" ||
      -z "${_release}" ]]; then
  printf 'Failed to determine Chromium Clang version\n' >&2
  return 1
fi

# Convert Chromium's revision to an Arch-compatible version.
# Example: llvmorg-24-init-7747-g62397f8b-67
#       -> 24.r7747.g62397f8b.s67
if [[ "${_revision}" =~ ^llvmorg-[0-9]+-init-([0-9]+)-g([[:xdigit:]]+)$ ]]; then
  pkgver="${_release}.r${BASH_REMATCH[1]}.g${BASH_REMATCH[2]}.s${_subrevision}"
else
  printf 'Unexpected LLVM revision: %s\n' "${_revision}" >&2
  return 1
fi

_archive="clang-${_revision}-${_subrevision}.tar.xz"

source=(
  "${_archive}::https://commondatastorage.googleapis.com/chromium-browser-clang/Linux_x64/${_archive}"
)
sha256sums=('SKIP')
noextract=("${_archive}")

package() {
  local dest="${pkgdir}/opt/chromium-clang"

  install -dm755 "${dest}"
  bsdtar -xf "${srcdir}/${_archive}" -C "${dest}"
}

