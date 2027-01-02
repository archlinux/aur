# Maintainer: Adiker <40745238+Adiker@users.noreply.github.com>
# Prebuilt AMD Zen 3 (znver3) Linux Salkim kernel packages from GitHub Releases.

pkgbase=linux-salkim-zen3-bin
pkgname=('linux-salkim-zen3-bin' 'linux-salkim-zen3-headers-bin')
pkgver=7.4.0
pkgrel=7
_tag='zen3-v7.4.0-7-35ed890f18bd9b5c'
_upstream_pkgbase='linux-salkim-zen3'
pkgdesc='Linux Salkim kernel with AMDGPU and ntsync IOCP improvements (prebuilt for AMD Zen 3)'
arch=('x86_64')
url='https://github.com/Adiker/linux-salkim'
license=('GPL-2.0-only')
options=('!strip' '!debug' '!lto')
source_x86_64=(
  "${url}/releases/download/${_tag}/${_upstream_pkgbase}-${pkgver}-${pkgrel}-x86_64.pkg.tar.zst"
  "${url}/releases/download/${_tag}/${_upstream_pkgbase}-headers-${pkgver}-${pkgrel}-x86_64.pkg.tar.zst"
)
noextract=(
  "${_upstream_pkgbase}-${pkgver}-${pkgrel}-x86_64.pkg.tar.zst"
  "${_upstream_pkgbase}-headers-${pkgver}-${pkgrel}-x86_64.pkg.tar.zst"
)
sha256sums_x86_64=(
  '1ee5e7dbf0500a2f436cfea00fe4cc835f5fd93978ee340882ca7b596d41fcf6'
  '6fa7d14b73f966cdfee9175d5afbba01272b89187e16b60bc76b24e78a8005ec'
)

package_linux-salkim-zen3-bin() {
  pkgdesc='The Linux Salkim kernel and modules with AMDGPU and ntsync IOCP improvements (prebuilt for AMD Zen 3)'
  depends=('coreutils' 'kmod' 'initramfs')
  optdepends=(
    'wireless-regdb: to set the correct wireless channels of your country'
    'linux-firmware: firmware images needed for some devices'
    'modprobed-db: Keeps track of EVERY kernel module that has ever been probed - useful for those of us who make localmodconfig'
    'scx-scheds: to use sched-ext schedulers'
  )
  provides=(
    VIRTUALBOX-GUEST-MODULES WIREGUARD-MODULE KSMBD-MODULE NTSYNC-MODULE
    "${_upstream_pkgbase}=${pkgver}-${pkgrel}"
  )
  conflicts=("${_upstream_pkgbase}")

  bsdtar -xf "${srcdir}/${_upstream_pkgbase}-${pkgver}-${pkgrel}-x86_64.pkg.tar.zst" \
    --exclude='.BUILDINFO' --exclude='.MTREE' --exclude='.PKGINFO' \
    -C "${pkgdir}"
}

package_linux-salkim-zen3-headers-bin() {
  pkgdesc='Headers and scripts for building modules for the Linux Salkim kernel (prebuilt for AMD Zen 3)'
  depends=(
    binutils
    clang
    glibc
    libelf
    libgcc
    lld
    llvm
    openssl
    pahole
    xxhash
    zlib
    zstd
    "linux-salkim-zen3-bin=${pkgver}-${pkgrel}"
  )
  provides=(
    LINUX-HEADERS
    "${_upstream_pkgbase}-headers=${pkgver}-${pkgrel}"
  )
  conflicts=("${_upstream_pkgbase}-headers")

  bsdtar -xf "${srcdir}/${_upstream_pkgbase}-headers-${pkgver}-${pkgrel}-x86_64.pkg.tar.zst" \
    --exclude='.BUILDINFO' --exclude='.MTREE' --exclude='.PKGINFO' \
    -C "${pkgdir}"
}
