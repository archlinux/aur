# Maintainer: nVjhNFGQWoBQEthk

_pkgname_base=pixivfe
pkgname=$_pkgname_base-git
pkgver=v3.1.0.r368.g784463a
pkgrel=1
pkgdesc='An open source alternative frontend for Pixiv'
arch=('any')
url='https://gitlab.com/pixivfe/PixivFE'
license=('AGPL-3.0-only')
makedepends=('go' 'git')
provides=($_pkgname_base)
conflicts=($_pkgname_base $pkgname)
source=("$pkgname::git+$url.git"
		"pixivfe.service"
		"pixivfe.tmpfiles"
		"pixivfe.sysusers")
sha256sums=('SKIP'
			'SKIP'
			'SKIP'
			'SKIP')

pkgver() {
	cd "$srcdir/$pkgname"
	git describe --long --tags --abbrev=7 | sed 's/\([^-]*-g\)/r\1/;s/-/./g'
}

prepare() {
    cd "$srcdir/$pkgname"
    export CGO_ENABLED=0
    go mod download
}

build() {
    cd "$srcdir/$pkgname"
	go tool templ generate
    go build -v \
      -trimpath \
      -buildmode=pie \
      -mod=readonly \
      -modcacherw \
      -ldflags "-extldflags=-static \
      -X gitlab.com/pixivfe/pixivfe/config.revision=$pkgver" \
      -o $_pkgname_base \
      .
}

package() {
	cd "$srcdir"
	install -vDm755 "$srcdir/$pkgname/$_pkgname_base" "$pkgdir/usr/bin/$_pkgname_base"
	install -Dm644 "$srcdir/$pkgname/deploy/.env.example" "$pkgdir/etc/pixivfe/pixivfe.env"
	install -Dm644 "$srcdir/$pkgname/deploy/Caddyfile" "$pkgdir/usr/share/pixivfe/caddy/Caddyfile"
	install -Dm644 "$srcdir/$pkgname/deploy/pixiv-media.caddy" "$pkgdir/usr/share/pixivfe/caddy/pixiv-media.caddy"
	install -Dm644 "$srcdir/$pkgname/deploy/prepare-account.sh" "$pkgdir/usr/share/pixivfe/prepare-account.sh"
	install -Dm644 pixivfe.service "$pkgdir/usr/lib/systemd/system/pixivfe.service"
	install -Dm644 pixivfe.tmpfiles "$pkgdir/usr/lib/tmpfiles.d/pixivfe.conf"
	install -Dm644 pixivfe.sysusers "$pkgdir/usr/lib/sysusers.d/pixivfe.conf"
	install -Dm644 "$srcdir/$pkgname/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
backup=('etc/pixivfe/pixivfe.env')
