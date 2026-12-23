# Maintainer: Jens Staal <staal1978@gmail.com>
#
# Builds nothing at package time: the sources go to /usr/src and DKMS
# compiles the modules for every installed kernel (and again after each
# kernel upgrade).  Install the headers of your kernel(s) too, e.g.
# linux-headers, linux-lts-headers or linux-zen-headers.

pkgname=linux-abiemu-git
_pkgname=linux-abiemu
pkgver=r0
pkgrel=1
pkgdesc="Kernel modules to run FreeBSD, NetBSD, OpenBSD, illumos and Plan 9 binaries on Linux (DKMS)"
arch=(x86_64)
url="https://github.com/staalmannen/linux-abiemu"
license=(GPL-2.0-only)
depends=(dkms)
makedepends=(git)
optdepends=(
  'linux-headers: to build the modules for the linux kernel'
  'python: scripts to fetch and convert foreign root trees'
)
provides=("$_pkgname" "$_pkgname-dkms")
conflicts=("$_pkgname" "$_pkgname-dkms")
source=("git+$url.git")
sha256sums=(SKIP)

pkgver() {
  cd "$_pkgname"
  printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

prepare() {
  cd "$_pkgname"
  sed -i "s/^PACKAGE_VERSION=.*/PACKAGE_VERSION=\"$pkgver\"/" dkms.conf
}

package() {
  cd "$_pkgname"

  local dest="$pkgdir/usr/src/$_pkgname-$pkgver"
  install -d "$dest"
  cp -r --no-preserve=ownership \
    Kbuild Makefile dkms.conf include core bsd freebsd netbsd openbsd \
    illumos plan9 p9net p9draw "$dest/"

  install -Dm755 scripts/abiemu-chroot "$pkgdir/usr/bin/abiemu-chroot"
  install -Dm755 -t "$pkgdir/usr/share/$_pkgname/scripts" \
    scripts/fetch-roots.sh scripts/fetch-oci-rootfs.py scripts/elf2aout.py
  install -Dm644 -t "$pkgdir/usr/share/doc/$_pkgname" README.md docs/DESIGN.md
}

