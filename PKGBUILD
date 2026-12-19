# Maintainer: Mohamed Sobh <m@sobh.dev>
pkgname=upkg
pkgver=0.2.0 # x-release-please-version
pkgrel=1
pkgdesc='One package command and package catalog for Arch, Void, Debian, Fedora, and OpenBSD'
arch=('any')
url='https://github.com/sobh/upkg'
license=('GPL-3.0-or-later')
depends=('awk' 'coreutils' 'findutils' 'pacman' 'sed' 'sh')
optdepends=(
	'curl: Repology lookups and catalog update'
	'jq: Repology lookups and catalog update'
	'yay: installing AUR packages'
	'paru: installing AUR packages'
	'pacman-contrib: prune keeping package versions'
	'expac: catalog update'
	'github-cli: catalog update for GitHub repositories'
)
source=("$pkgname-$pkgver.tar.gz::$url/archive/v$pkgver.tar.gz")
# The release workflow sets the checksum before publishing to the AUR.
sha256sums=('879c33d1b2d1b5fabe560455b2eccdc9f3122c755dd87b048b5d57e3d113c303')

check() {
	cd "$pkgname-$pkgver"
	UPKG_SYSTEM=arch sh ./upkg -V
	UPKG_SYSTEM=arch sh ./upkg catalog check
}

package() {
	cd "$pkgname-$pkgver"
	sh install.sh -s -p /usr -d "$pkgdir"
}
