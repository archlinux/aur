# Maintainer: Theodore Huang <teddyhuangnan@gmail.com>
#
# Generated from a template by an automated updater;
# changes made here are overwritten by the next update.

_basename=rex
_channel=snapshot
pkgname=rex-snapshot-bin
pkgver=1.0.2alpha3101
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

sha256sums_x86_64=('e42afaeecc22b91578eaa49a8c04cb04f9e551756ec4e7c8d1f2f82456ff0406')
sha256sums_aarch64=('a21d9565ed1e7759313aa819627833e360c7e6f14601040263e8e16cf3df59e1')

package() {
  bsdtar -xf "$srcdir/${_pkg}-${CARCH}.pkg.tar.zst" -C "$pkgdir" \
    --exclude '.PKGINFO' --exclude '.MTREE' --exclude '.INSTALL' --exclude '.BUILDINFO'
}
