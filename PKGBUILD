# Maintainer: Theodore Huang <teddyhuangnan@gmail.com>
#
# Generated from a template by an automated updater;
# changes made here are overwritten by the next update.

_basename=rex
_channel=snapshot
pkgname=rex-snapshot-bin
pkgver=1.1.0alpha3574
pkgrel=1
# Release number of Superlogical's own Arch package, which this repackages.
_upstream_rel=1
pkgdesc="The multiplexer for all work (Superlogical Rex server and CLI, snapshot channel)"
arch=("x86_64" "aarch64")
url="https://www.superlogical.com/rex"
license=("LicenseRef-Proprietary")
depends=("glibc" "pam")
optdepends=("systemd: rex, rex-login-server and per-user services")
provides=("$_basename")
# perl-rex also installs /usr/bin/rex. Conflicting with "rex" also keeps the
# stable, preview and snapshot packages (which all provide it) apart.
conflicts=("$_basename" "perl-rex")
backup=(
  "etc/pam.d/rex-login-server"
  "etc/rex/accounts.jsonc"
  "etc/ssh/ssh_config.d/50-rex.conf"
)
install=rex.install
options=("!debug" "!strip")
makedepends=("libarchive")

_repo="https://pkgs.superlogical.com/rex/arch/${_channel}"
_pkg="${_basename}-${pkgver}-${_upstream_rel}"
source_x86_64=("${_pkg}-x86_64.pkg.tar.zst::${_repo}/x86_64/${_pkg}-x86_64.pkg.tar.zst")
source_aarch64=("${_pkg}-aarch64.pkg.tar.zst::${_repo}/aarch64/${_pkg}-aarch64.pkg.tar.zst")
noextract=("${_pkg}-x86_64.pkg.tar.zst" "${_pkg}-aarch64.pkg.tar.zst")

sha256sums_x86_64=('e1bc81745675d0888ba46abe958a18fc9eb6a5e357412f8fc4b4fcb923873f9c')
sha256sums_aarch64=('ebaecd62704a5c475c6a693596b006e6ca478ea3d890bf444f0ce484c79ca645')

package() {
  bsdtar -xf "$srcdir/${_pkg}-${CARCH}.pkg.tar.zst" -C "$pkgdir" \
    --exclude '.PKGINFO' --exclude '.MTREE' --exclude '.INSTALL' --exclude '.BUILDINFO'
}
