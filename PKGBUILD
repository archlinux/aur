# Maintainer: Equinox6002 <sp657yjetjp+de4x4jgn at mailbox dot org>

pkgname=ozzy-dkms-git
_pkgname=ozzy
pkgver=r398.e09e6c1
pkgrel=1
pkgdesc="ALSA driver for Ploytec-based USB audio interfaces (Dynacord CMS-3/PowerMate-3, Allen & Heath Xone, Akai EIE Pro, ...) - DKMS"
arch=('any')
url="https://github.com/mischa85/Ozzy"
license=('MIT')
depends=('dkms')
makedepends=('git')
optdepends=('linux-headers: build the module for the linux kernel'
            'linux-lts-headers: build the module for the linux-lts kernel')
provides=('ozzy-dkms')
conflicts=('ozzy-dkms')
source=("$_pkgname::git+https://github.com/mischa85/Ozzy.git")
sha256sums=('SKIP')

pkgver() {
  cd "$_pkgname"
  printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

package() {
  cd "$_pkgname"
  local dest="$pkgdir/usr/src/$_pkgname-$pkgver"

  # The Linux module builds from linux/ and needs common/ and engine/.
  install -d "$dest"
  cp -r linux common engine "$dest/"
  install -m644 dkms.conf "$dest/dkms.conf"

  # DKMS requires /usr/src/<name>-<version> to match PACKAGE_VERSION.
  sed -i "s/^PACKAGE_VERSION=.*/PACKAGE_VERSION=\"$pkgver\"/" "$dest/dkms.conf"

  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
