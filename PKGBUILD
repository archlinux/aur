# Maintainer: HawkinsTheWizard <it at captainhawkins dot info>
# Contributor: Albert Mikaelyan <tahvok at gmail dot com>
# Contributor: mrypsilon
# Contributor: Nemotron (AI language model trained by researchers from NVIDIA)

pkgbase=gridcoinresearch-git
pkgname=(gridcoinresearch-qt-git gridcoinresearchd-git)
pkgrel=3
pkgver=5.5.3.0
pkgdesc="A cryptocurrency that rewards users for participating on the BOINC network"
makedepends=('git' 'cmake' 'boost' 'qt6-tools' 'qt6-5compat')
depends=('db5.3' 'libzip' 'boost-libs' 'miniupnpc' 'qrencode' 'qt6-base' 'qt6-charts' 'qt6-svg')
optdepends=('boinc: to earn Gridcoin rewards by doing computational research')

arch=('x86_64' 'i686' 'armv7h' 'aarch64')
url="https://gridcoin.us"
license=('custom:gridcoin')

_sourcename="Gridcoin-Research"

source=("git+https://github.com/gridcoin-community/Gridcoin-Research.git#branch=master")
# VCS (git) sources cannot be checksummed before cloning; the tree changes per commit.
sha256sums=('SKIP')

pkgver() {
  cd "$srcdir/$_sourcename"
  git describe --tags --abbrev=0
}

build() {
  cd "$srcdir/$_sourcename"
  ./build_targets.sh TARGET=native CLEAN_BUILD=true BUILD_TYPE=Release SKIP_DEPS=true
}

package_gridcoinresearch-qt-git() {
  pkgdesc="A cryptocurrency that rewards users for participating on the BOINC network (Qt GUI)"
  depends=('db5.3' 'libzip' 'boost-libs' 'miniupnpc' 'qrencode' 'qt6-base' 'qt6-charts' 'qt6-svg')
  optdepends=('boinc: to earn Gridcoin rewards by doing computational research')
  conflicts=('gridcoinresearch-daemon' 'gridcoinresearchd' 'gridcoinresearch' 'gridcoinresearch-qt' 'gridcoinresearchd-git')

  cd "$srcdir/$_sourcename"
  install -Dm755 build/bin/gridcoinresearch "$pkgdir/usr/bin/gridcoinresearch"
  cp -r ${srcdir}/${_sourcename}/share ${pkgdir}/usr/share/
  install -Dm644 doc/gridcoinresearch.1 "$pkgdir/usr/share/man/man1/gridcoinresearch.1"
  install -Dm644 COPYING "$pkgdir/usr/share/licenses/$pkgname/COPYING"
}

package_gridcoinresearchd-git() {
  pkgdesc="A cryptocurrency that rewards users for participating on the BOINC network (Daemon/CLI)"
  depends=('db5.3' 'libzip' 'boost-libs' 'miniupnpc' 'qrencode' 'qt6-base' 'qt6-charts' 'qt6-svg')
  optdepends=('boinc: to earn Gridcoin rewards by doing computational research')
  replaces=('gridcoinresearch-daemon' 'gridcoindresearch-qt' 'gridcoinresearchd')
  conflicts=('gridcoinresearch-daemon' 'gridcoindresearch-qt' 'gridcoinresearchd' 'gridcoinresearch' 'gridcoinresearch-qt' 'gridcoinresearch-qt-git')

  cd "$srcdir/$_sourcename"
  install -Dm755 build/bin/gridcoinresearchd "$pkgdir/usr/bin/gridcoinresearchd"
  install -Dm644 doc/gridcoinresearchd.1 "$pkgdir/usr/share/man/man1/gridcoinresearchd.1"
  install -Dm644 COPYING "$pkgdir/usr/share/licenses/$pkgname/COPYING"
}
