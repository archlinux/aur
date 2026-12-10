# Maintainer: nVjhNFGQWoBQEthk

_pkgname=wikiless
pkgname=$_pkgname-git
pkgver=r735.169523f
pkgrel=1
pkgdesc='Wikiless is a free, open-source Wikipedia alternative, focused on privacy.'
url='https://github.com/tiekoetter/wikiless'
arch=('x86_64')
license=('AGPL-3.0')
makedepends=('npm' 'git')
depends=('redis')
provides=($_pkgname)
conflicts=($_pkgname)
source=(
	"$_pkgname::git+$url"
	'wikiless.service'
	'wikiless.sysusers'
	'wikiless.tmpfiles'
)
sha256sums=('SKIP' 'SKIP' 'SKIP' 'SKIP')

pkgver() {
	  cd "$srcdir/$_pkgname"
	  printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

build() {
	cd "$srcdir/$_pkgname"

	npm install --cache "$srcdir/npm-cache"
}

package() {
	cd "$srcdir/$_pkgname"

	install -Dm644 package.json "$pkgdir/usr/share/$pkgname/package.json"
	install -Dm644 package-lock.json "$pkgdir/usr/share/$pkgname/package-lock.json"
	install -Dm644 wikiless.config "$pkgdir/usr/share/$pkgname/wikiless.config"
	cp -r node_modules "$pkgdir/usr/share/$pkgname/node_modules"
	cp -r src "$pkgdir/usr/share/$pkgname/src"
	cp -r static "$pkgdir/usr/share/$pkgname/static"

	install -d "$pkgdir/etc"
	ln -s "/usr/share/$pkgname/wikiless.config" "$pkgdir/etc/wikiless.config"

	ln -s "/var/lib/$pkgname/media" "$pkgdir/usr/share/$pkgname/media"

	install -Dm644 "$srcdir/wikiless.service" "$pkgdir/usr/lib/systemd/system/wikiless.service"
	install -Dm644 "$srcdir/wikiless.sysusers" "$pkgdir/usr/lib/sysusers.d/wikiless.conf"
	install -Dm644 "$srcdir/wikiless.tmpfiles" "$pkgdir/usr/lib/tmpfiles.d/wikiless.conf"

	install -Dm644 LICENSE.md "$pkgdir/usr/share/licenses/$pkgname/LICENSE.md"
}
backup=("usr/share/$pkgname/wikiless.config")
