# Maintainer: Senan Kelly <senan@senan.xyz>

pkgname=pimsync-git
_pkgname=pimsync
pkgver=0.7.2.r11.g30ea5bc
pkgrel=1
pkgdesc='Synchronize calendars and contacts'
arch=(x86_64)
url='https://pimsync.whynothugo.nl/'
license=('EUPL-1.2')
depends=('libgcc' 'sqlite')
makedepends=('git' 'rust')
provides=('pimsync')
conflicts=('pimsync')
options=(!lto)
source=('git+https://git.sr.ht/~whynothugo/pimsync'
        'git+https://git.sr.ht/~whynothugo/vstorage'
        'git+https://git.sr.ht/~whynothugo/libdav'
        'git+https://git.sr.ht/~whynothugo/libjmap')
md5sums=('SKIP' 'SKIP' 'SKIP' 'SKIP')

pkgver() {
	cd "$_pkgname"
	git describe --long --tags --abbrev=7 | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

prepare() {
	cd "$_pkgname"
	git submodule init
	git config submodule.vstorage.url "$srcdir/vstorage"
	git -c protocol.file.allow=always submodule update
	cd vstorage
	git submodule init
	git config submodule.libdav.url "$srcdir/libdav"
	git config submodule.libjmap.url "$srcdir/libjmap"
	git -c protocol.file.allow=always submodule update
	cd ..
	cargo fetch --locked --target "$(rustc --print host-tuple)"
}

build() {
	cd "$_pkgname"
	cargo build -p pimsync --release --locked --offline
}

package() {
	cd "$_pkgname"
	install -Dm755 target/release/pimsync -t "$pkgdir/usr/bin"
	install -Dm644 pimsync.1 -t "$pkgdir/usr/share/man/man1"
	install -Dm644 pimsync.conf.5 -t "$pkgdir/usr/share/man/man5"
	install -Dm644 pimsync-migration.7 pimsync-status.7 -t "$pkgdir/usr/share/man/man7"
	install -Dm644 contrib/_pimsync -t "$pkgdir/usr/share/zsh/site-functions"
	install -Dm644 LICENCE -t "$pkgdir/usr/share/licenses/$pkgname"
}
