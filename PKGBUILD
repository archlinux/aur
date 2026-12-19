# Maintainer: Mohamed Sobh <m@sobh.dev>
pkgname=upkg-git
_pkgname=upkg
pkgver=0.1.0
pkgrel=1
pkgdesc='One package command and package catalog for Arch, Void, Debian, Fedora, and OpenBSD (development version)'
arch=('any')
url='https://github.com/sobh/upkg'
license=('GPL-3.0-or-later')
depends=('awk' 'coreutils' 'findutils' 'pacman' 'sed' 'sh')
makedepends=('git')
optdepends=(
	'curl: Repology lookups and catalog update'
	'jq: Repology lookups and catalog update'
	'yay: installing AUR packages'
	'paru: installing AUR packages'
	'pacman-contrib: prune keeping package versions'
	'expac: catalog update'
	'github-cli: catalog update for GitHub repositories'
)
provides=("$_pkgname")
conflicts=("$_pkgname")
source=("$_pkgname::git+$url.git")
sha256sums=('SKIP')

pkgver() {
	cd "$_pkgname"
	# The last tag, the commits since, and the commit: 0.1.0.r3.gabc1234.
	git describe --long --tags --abbrev=7 2>/dev/null |
		sed 's/^v//; s/\([^-]*-g\)/r\1/; s/-/./g' ||
		printf '0.0.0.r%s.g%s' "$(git rev-list --count HEAD)" \
			"$(git rev-parse --short=7 HEAD)"
}

check() {
	cd "$_pkgname"
	UPKG_SYSTEM=arch sh ./upkg -V
	UPKG_SYSTEM=arch sh ./upkg catalog check
}

package() {
	cd "$_pkgname"
	sh install.sh -s -p /usr -d "$pkgdir"
}
