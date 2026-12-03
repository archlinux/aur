# Maintainer: CheatGear <noreply@cheatgear.com>
# Prebuilt binary package: the upstream archive already carries the filesystem tree the packages
# install (binary, desktop entry, icons, SDK, license).
pkgname=cheatgear-bin
_pkgname=cheatgear
pkgver=1.8.0
pkgrel=3
pkgdesc="Game memory editing and reverse-engineering toolkit"
arch=('x86_64')
url="https://cheatgear.com"
license=('custom:Proprietary')
depends=('glibc' 'libstdc++' 'libgcc' 'libcap')
provides=('cheatgear')
# The `cheatgear` meta package owns the plain name and depends on this one; a conflict here would
# make the meta package uninstallable.
options=('!strip' '!debug')
install=cheatgear-bin.install
source=("${pkgname}-${pkgver}.tar.gz::https://github.com/CheatGear/cg/releases/download/v1.8.0/cheatgear-v1.8.0-x86_64-unknown-linux-gnu.tar.gz")
sha256sums=('f3a5703042c0896020bd842e0975dc4b1eb496e177acf18be486c92e5763f69c')

package() {
  cp -a "${srcdir}/usr" "${pkgdir}/"
  # The package manager owns this installation, so the app must not update itself; this is the
  # persisted switch the updater reads, not just the /usr/bin path check.
  install -d "${pkgdir}/etc/cheatgear"
  printf '%s' '{"auto_update": false}' > "${pkgdir}/etc/cheatgear/settings.json"
}
