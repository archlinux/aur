# Maintainer: nVjhNFGQWoBQEthk

_pkgname_base=shitter
pkgname=$_pkgname_base-git
pkgver=r1397.9a309eb
pkgrel=1
pkgdesc='Alternative Twitter front-end. Fork of zedeus/nitter.'
arch=('x86_64')
url='https://codeberg.org/shitter/shitter'
license=('AGPL-3.0-only')
makedepends=('nim' 'libsass' 'pcre' 'git')
optdeps=('valkey')
provides=(nitter)
conflicts=(nitter nitter-git $_pkgname_base $pkgname)
source=("$pkgname::git+$url.git"
		"shitter.sysusers")
sha256sums=('SKIP' 'SKIP')

pkgver() {
  cd "$pkgname"
  printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

prepare() {
    cd "$srcdir/$pkgname"

	touch sessions.jsonl
}

build() {
    cd "$srcdir/$pkgname"

	nimble -l build -d:danger --mm:refc
	nimble -l scss
	nimble -l md
}

package() {
	cd "$srcdir"
	install -Dm755 "$srcdir/$pkgname/nitter" "$pkgdir/usr/share/$pkgname/nitter"

	install -Dm644 "$srcdir/$pkgname/nitter.example.conf" "$pkgdir/usr/share/$pkgname/nitter.conf"
	install -Dm644 "$srcdir/$pkgname/sessions.jsonl" "$pkgdir/usr/share/$pkgname/sessions.jsonl"

	cp -r "$srcdir/$pkgname/public" "$pkgdir/usr/share/$pkgname/public"

	install -d "$pkgdir/etc"
	ln -s "/usr/share/$pkgname" "$pkgdir/etc/$pkgname"

	install -Dm644 "$srcdir/shitter.sysusers" "$pkgdir/usr/lib/sysusers.d/shitter.conf"

	install -Dm644 "$srcdir/$pkgname/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
backup=("usr/share/$pkgname/nitter.conf" "usr/share/$pkgname/sessions.jsonl")
