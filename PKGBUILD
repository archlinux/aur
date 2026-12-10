# Maintainer: nVjhNFGQWoBQEthk

_pkgname_base=gothub
pkgname=$_pkgname_base-git
pkgver=r509.64c79f2
pkgrel=1
pkgdesc='Alternative front-end for GitHub written in Go.'
arch=('x86_64')
url='https://codeberg.org/gothub/gothub'
license=('AGPL-3.0-only')
makedepends=('go' 'git')
provides=($_pkgname_base)
conflicts=($_pkgname_base $pkgname)
source=("$pkgname::git+$url.git"
		"gothub.service"
		"gothub.sysusers")
sha256sums=('SKIP'
			'SKIP'
			'SKIP')

pkgver() {
  cd "$pkgname"
  printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

prepare() {
    cd "$srcdir/$pkgname"
	export GOPATH="$srcdir"
    go mod download -modcacherw

	touch "$srcdir/$_pkgname_base.env"

	cat > "$srcdir/$_pkgname_base" <<EOF
#!/bin/sh
cd /usr/share/$pkgname || exit
exec /usr/share/$pkgname/$_pkgname_base "\$@"
EOF
}

build() {
    cd "$srcdir/$pkgname"
    go build -v \
      -trimpath \
      -buildmode=pie \
      -mod=readonly \
      -modcacherw \
      -ldflags "-linkmode external" \
      -o $_pkgname_base
}

package() {
	cd "$srcdir"
	install -Dm755 "$srcdir/$pkgname/$_pkgname_base" "$pkgdir/usr/share/$pkgname/$_pkgname_base"
	cp -r "$srcdir/$pkgname/public" "$pkgdir/usr/share/$pkgname/public"
	cp -r "$srcdir/$pkgname/views" "$pkgdir/usr/share/$pkgname/views"

	install -Dm755 "$srcdir/$_pkgname_base" "$pkgdir/usr/bin/$_pkgname_base"

	install -Dm644 "$srcdir/$_pkgname_base.env" "$pkgdir/etc/$_pkgname_base.env"

	install -Dm644 "$srcdir/$pkgname/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"

	install -Dm644 gothub.service "$pkgdir/usr/lib/systemd/system/gothub.service"
	install -Dm644 gothub.sysusers "$pkgdir/usr/lib/sysusers.d/gothub.conf"
}
backup=("etc/$_pkgname_base.env")
