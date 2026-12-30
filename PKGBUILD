# Maintainer: Dimitris Gerasimou <gerasimou.dev at posteo dot net>
pkgname=gpuprofile-git
_pkgname=gpuprofile
pkgver=r8.9a27664
pkgrel=1
pkgdesc="Chooses which GPU of a laptop drives the display session"
arch=(x86_64)
url="https://github.com/dimgerasimou/gpuprofile"
license=(GPL-3.0-or-later)
depends=(glibc systemd)
makedepends=(git)
optdepends=('sudo: switch once without a password, see /usr/share/doc/gpuprofile')
options=(!debug)
provides=("$_pkgname")
conflicts=("$_pkgname")
backup=(etc/gpuprofile.conf)
source=("$_pkgname::git+$url.git")
sha256sums=(SKIP)

pkgver() {
	cd "$_pkgname"
	printf 'r%s.%s' "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

build() {
	cd "$_pkgname"
	make PREFIX=/usr
}

package() {
	cd "$_pkgname"
	make PREFIX=/usr DESTDIR="$pkgdir" install
	install -d "$pkgdir/usr/share/doc/gpuprofile"
	sed 's|@BINDIR@|/usr/bin|g; s|@GROUP@|wheel|g' gpuprofile.sudoers > "$pkgdir/usr/share/doc/gpuprofile/sudoers"
}
