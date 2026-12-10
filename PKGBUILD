# Maintainer: CheatGear <noreply@cheatgear.com>
# Prebuilt binary package: the upstream archive already carries the filesystem tree the packages
# install (binary, desktop entry, icons, SDK, license).
pkgname=cheatgear-bin
_pkgname=cheatgear
pkgver=1.8.1
pkgrel=1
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
source=("${pkgname}-${pkgver}.tar.gz::https://github.com/CheatGear/cg/releases/download/v1.8.1/cheatgear-v1.8.1-x86_64-unknown-linux-gnu.tar.gz")
sha256sums=('6b441cb630a6e5cc259472a123e93f9bbc9bb5430935563f1419fd14fb951dd1')

package() {
  cp -a "${srcdir}/usr" "${pkgdir}/"
  # The package manager owns this installation, so the app must not update itself; this is the
  # persisted switch the updater reads, not just the /usr/bin path check.
  install -d "${pkgdir}/etc/cheatgear"
  printf '%s' '{"auto_update": false}' > "${pkgdir}/etc/cheatgear/settings.json"
}
