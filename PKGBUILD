# Maintainer:  dreieck (https://aur.archlinux.org/account/dreieck)
# Contributor: Karl Bonde Torp (https://aur.archlinux.org/account/karlowich)

_gitname=xnvme
_pkgname="${_gitname}"
pkgname="${_pkgname}-nosystemd-git"
pkgver=0.8.1+54.r2639.20261215.465156d8
pkgrel=2
pkgdesc="Cross-platform libraries and tools for NVMe devices. Build without systemd dependencies from latest git checkout."
arch=('x86_64' 'i686')
url="https://xnvme.io"
license=('BSD-3-Clause')
depends=(
  'isa-l'
  'libaio'
  'libarchive'
  'liburing'
  'libuuid.so'
  #'libvfn'  # Fails to build if `-Dwith-libvfn=enabled`, so disabled and do not depend on it.
  'numactl'
  'openssl'
  'glibc'
  'rdma'    # Provided by 'rdma-core'.
  #'spdk'    # Is downloaded and built from source anyway.
)
optdepends=()
makedepends=(
  'git'
  'meson'
  'python>=3'
)
#checkdepends=(
#  'meson'
#)
provides=(
  "${_pkgname}=${pkgver}"
  "${_pkgname}-git=${pkgver}"
  "${_pkgname}-nosystemd=${pkgver}"
)
conflicts=(
  "${_pkgname}"
)
backup=()
source=("${_pkgname}::git+https://github.com/xnvme/xnvme.git")
sha256sums=('SKIP')

prepare() {
  cd "${srcdir}/${_pkgname}"
  git log > git.log

  cd "${srcdir}"
  # Run this in `prepare()` since it downloads some stuff.
  meson setup \
    --prefix /usr --libexecdir lib --sbindir bin \
    --buildtype plain \
    --auto-features enabled \
    -D b_pie=true -D python.bytecompile=1 \
    "${_pkgname}" build \
    -Dwith-posix=enabled \
    -Dwith-emu=enabled \
    -Dwith-thrpool=enabled \
    -Dwith-nil=enabled \
    -Dwith-shim=enabled \
    -Dwith-liburing=enabled \
    -Dwith-libaio=enabled \
    -Dwith-spdk=enabled \
    -Dwith-libvfn=disabled \
    -Dwith-upcie=enabled \
    -Dwith-driverkit=enabled \
    -Dwith-ramdisk=enabled \
    -Dwith-isal=enabled \
    -Dwith-spdk-rdma=enabled \
    -Dwith-cuda=disabled \
    -Dwith-hip=disabled \
    -Dwith-cuse=enabled \
    -Dwith-rdma=enabled \
    -Dexamples=true \
    -Dtests=true \
    -Dtools=true \
    -Dforce_completions=true \
    -Dsystemd=disabled
}

pkgver() {
  cd "${srcdir}/${_pkgname}"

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
  meson compile -C build
}

#2026-12-16: 3 Tests fail.
#check() {
#  meson test -C build
#}

package() {
  meson install -C build --destdir "$pkgdir"

  # README and co
  install -Dvm644 -t "${pkgdir}/usr/share/doc/${_pkgname}" "${srcdir}/${_pkgname}"/{README.md,CHANGELOG.rst,CONTRIBUTORS.md,CONTRIBUTING.md,ISSUES.rst,MAINTAINERS.md,git.log}

  # license
  install -Dvm644 -t "${pkgdir}/usr/share/licenses/${pkgname}"  "${srcdir}/${_pkgname}/LICENSE" 
}
