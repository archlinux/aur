# Maintainer: Theodore Huang <teddyhuangnan@gmail.com>
#
# Generated from a template by an automated updater;
# changes made here are overwritten by the next update.
#
# Installs the OpenPGP keys that sign Superlogical's Rex pacman repository
# into /usr/share/pacman/keyrings, and (from upstream's own install hook)
# runs `pacman-key --populate rex`, which imports them into pacman's keyring
# and locally signs the keys listed in rex-trusted. Only useful if you add
# https://pkgs.superlogical.com/rex/arch/<channel> to pacman.conf; the
# rex-*-bin AUR packages do not need it.

_basename=rex-keyring
_channel=snapshot
pkgname=rex-keyring
pkgver=2026.09.18
pkgrel=1
# Release number of Superlogical's own Arch package, which this repackages.
_upstream_rel=1
pkgdesc="OpenPGP keys that sign the Superlogical Rex pacman repository"
arch=("any")
url="https://www.superlogical.com/rex"
license=("LicenseRef-Proprietary")
install=rex-keyring.install
makedepends=("libarchive")

_repo="https://pkgs.superlogical.com/rex/arch/${_channel}"
_pkg="${_basename}-${pkgver}-${_upstream_rel}-any.pkg.tar.zst"
# Saved under another name: upstream's file name is exactly the one makepkg
# gives the package it builds, and makepkg would take the download for an
# already built package. The same file is published under every
# architecture; take x86_64's.
_src="upstream-${_pkg}"
source=("${_src}::${_repo}/x86_64/${_pkg}")
noextract=("${_src}")
sha256sums=('7fb7eb9b0276c6d450b8cc1993d92abf96e0fdd373e5d6abb4b6315fa1f443c9')

package() {
  bsdtar -xf "$srcdir/${_src}" -C "$pkgdir" \
    --exclude '.PKGINFO' --exclude '.MTREE' --exclude '.INSTALL' --exclude '.BUILDINFO'
}
