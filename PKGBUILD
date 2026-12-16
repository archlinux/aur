# Maintainer:  dreieck (https://aur.archlinux.org/account/dreieck)

_gitname=libvfn
_pkgbase="${_gitname}"
pkgbase="${_pkgbase}-git"
pkgname=("${_pkgbase}-git" "${_pkgbase}-docs-git")
pkgver=5.1.0+103.r361.20260918.ba741f7
pkgrel=1
pkgdesc="A zero-dependency library for interacting with PCIe-based NVMe devices from user-space using the Linux kernel vfio-pci driver. Build from latest git."
arch=('x86_64' 'i686')
url="https://github.com/SamsungDS/libvfn"
license=('LGPL-2.1-or-later' 'MIT')
makedepends=(
  'git'
  'libnvme'
  'meson'
  'ninja'
  'python-sphinx'
  'python-sphinx_rtd_theme'
)
checkdepends=(
  'meson'
  'ninja'
)
source=("${_pkgbase}::git+${url}.git")
sha256sums=('SKIP')

prepare() {
  cd "${srcdir}/${_pkgbase}"
  git log > git.log
}

pkgver() {
  cd "${srcdir}/${_pkgbase}"

  _ver="$(git describe --tags | sed -E -e 's|^[vV]||' -e 's|-g[0-9a-f]*$||' -e 's|-|+|g')"
  _rev="$(git rev-list --count HEAD)"
  _date="$(git log -1 --date=format:"%Y%m%d" --format="%ad")"
  _hash="$(git rev-parse --short HEAD)"

  if [ -z "${_ver}" ]; then
    error "Version could not be determined."
    return 1
  else
    printf '%s' "${_ver}.r${_rev}.${_date}.${_hash}"
  fi
}

build() {
  arch-meson "${_pkgbase}" build \
    -Dprofiling=false \
    -Dlibnvme=enabled \
    -Ddocs=enabled \
    -Diommufd=enabled

  meson compile -C build
}

check() {
  meson test -C build
}

package_libvfn-git() {
  pkgdesc="A zero-dependency library for interacting with PCIe-based NVMe devices from user-space using the Linux kernel vfio-pci driver. Build from latest git."
  depends=(
    'libgcc'
    'glibc'
  )
  provides=(
    "${_pkgbase}=${pkgver}"
    "vfntool=${pkgver}"
    "vfntool-git=${pkgver}"
  )
  conflicts=(
    "${_pkgbase}"
    "vfntool"
  )

  meson install -C build --destdir "$pkgdir"

  # README and co
  install -Dvm644 -t "${pkgdir}/usr/share/doc/${_pkgbase}" "${srcdir}/${_pkgbase}"/{AUTHORS,CHANGELOG.md,CONTRIBUTING.rst,CONTRIBUTORS,README.rst,git.log}

  # license
  install -Dvm644 -t "${pkgdir}/usr/share/licenses/${pkgname}"  "${srcdir}/${_pkgbase}"/{COPYING,LICENSE}
}

package_libvfn-docs-git() {
  pkgdesc="Documentation for 'libvfn', a zero-dependency library for interacting with PCIe-based NVMe devices from user-space using the Linux kernel vfio-pci driver. Build from latest git."
  arch=('any')
  provides=(
    "${_pkgbase}-docs=${pkgver}"
  )
  conflicts=(
    "${_pkgbase}-docs"
  )

  # Documentation
  install -dvm755 "${pkgdir}/usr/share/doc/${_pkgbase}"
  cp -rv build/docs/manual "${pkgdir}/usr/share/doc/${_pkgbase}"/

  # license
  install -Dvm644 -t "${pkgdir}/usr/share/licenses/${pkgname}"  "${srcdir}/${_pkgbase}"/{COPYING,LICENSE}
}
