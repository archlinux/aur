# Maintainer: Mohamed Sobh <m@sobh.dev>
pkgname=upkg
pkgver=0.1.0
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
	'pacman-contrib: prune keeping package versions'
	'expac: catalog update'
	'github-cli: catalog update for GitHub repositories'
)
source=("$pkgname-$pkgver.tar.gz::$url/archive/v$pkgver.tar.gz")
# The release workflow sets the checksum before publishing to the AUR.
sha256sums=('779e4c9a7267fcac4633fd21612d2788059b575e22fa9a9045dbccbc864095ad')

check() {
	cd "$pkgname-$pkgver"
	UPKG_SYSTEM=arch sh ./upkg -V
	UPKG_SYSTEM=arch sh ./upkg catalog check
}

package() {
	cd "$pkgname-$pkgver"
	sh install.sh -p /usr -d "$pkgdir"
}
