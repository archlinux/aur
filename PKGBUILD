# Maintainer: Theodore Huang <teddyhuangnan@gmail.com>

_basename=rex
pkgname=${_basename}-bin
pkgver=1.0.1
pkgrel=1
_upstream_rel=1
pkgdesc="The multiplexer for all work (Superlogical Rex server and CLI)"
arch=("x86_64" "aarch64")
url="https://www.superlogical.com/rex"
license=("LicenseRef-Proprietary")
depends=("glibc" "pam")
optdepends=("systemd: rex, rex-login-server and per-user services")
provides=("$_basename")
conflicts=("$_basename" "perl-rex")
backup=(
  "etc/pam.d/rex-login-server"
  "etc/rex/accounts.jsonc"
  "etc/ssh/ssh_config.d/50-rex.conf"
)
install=rex.install
options=("!debug" "!strip")
makedepends=("libarchive")

_repo="https://pkgs.superlogical.com/rex/arch/stable"
source_x86_64=("${_basename}-${pkgver}-${_upstream_rel}-x86_64.pkg.tar.zst::${_repo}/x86_64/${_basename}-${pkgver}-${_upstream_rel}-x86_64.pkg.tar.zst")
source_aarch64=("${_basename}-${pkgver}-${_upstream_rel}-aarch64.pkg.tar.zst::${_repo}/aarch64/${_basename}-${pkgver}-${_upstream_rel}-aarch64.pkg.tar.zst")
noextract=("${_basename}-${pkgver}-${_upstream_rel}-"{x86_64,aarch64}".pkg.tar.zst")

sha256sums_x86_64=('a5cb5f6646e3958a55834bb870c94a2d8aca94717e89c97ac9dbd041cdeed0a1')
sha256sums_aarch64=('e2455566f7f18666f0e5fa4a7648dc7d4cc5c6146e9a7e5e16a7932d31ba4925')

package() {
  bsdtar -xf "$srcdir/${_basename}-${pkgver}-${_upstream_rel}-${CARCH}.pkg.tar.zst" \
    -C "$pkgdir" --exclude '.PKGINFO' --exclude '.MTREE' --exclude '.INSTALL' --exclude '.BUILDINFO'
}
