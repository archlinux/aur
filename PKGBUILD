# Maintainer: Tripod Networks Inc. <support@tripod.sh>
pkgbase=tripod
pkgname=(tripod tripod-app)
pkgver=0.0.2
pkgrel=1
arch=(x86_64 aarch64)
license=('LicenseRef-proprietary')
options=(!strip !debug)
source=(tripodd.service sh.tripod.app.desktop)
sha256sums=('023af59154959b8f3f87303c2d26b7137ac18ecc12ea919be9d35fb6fd3654fe' '707c4732751f6d19b75572d021a6ce9b7ec571ab530488c9851341f82c169cac')
source_x86_64=('https://storage.googleapis.com/tripod-client/releases/0.0.2/tripod-0.0.2-linux-amd64.tar.gz')
sha256sums_x86_64=('d48e1c73d426e967e37ab6ae932026ec6691f55fb24242b5ee47dc4fb21ce63f')
source_aarch64=('https://storage.googleapis.com/tripod-client/releases/0.0.2/tripod-0.0.2-linux-arm64.tar.gz')
sha256sums_aarch64=('14c0cc623b36bc3a7590d79e1213f09abef1c698f7884f3ef47cfc407547311a')

_tarball_top() {
	case "$CARCH" in
		x86_64) echo "$srcdir/tripod-$pkgver-linux-amd64" ;;
		aarch64) echo "$srcdir/tripod-$pkgver-linux-arm64" ;;
	esac
}

_tarball_root() {
	echo "$(_tarball_top)/usr/local"
}

package_tripod() {
	pkgdesc='Tripod tunnel client daemon and command line tool'
	depends=(systemd)
	install=tripod.install

	local root top
	root="$(_tarball_root)"
	top="$(_tarball_top)"
	install -Dm755 "$root/bin/tripod" "$pkgdir/usr/bin/tripod"
	install -Dm755 "$root/bin/tripodd" "$pkgdir/usr/bin/tripodd"
	install -Dm644 "$srcdir/tripodd.service" "$pkgdir/usr/lib/systemd/system/tripodd.service"
	install -Dm644 "$root/lib/sysusers.d/tripod.conf" "$pkgdir/usr/lib/sysusers.d/tripod.conf"
	install -Dm644 "$top/etc/polkit-1/rules.d/sh.tripod.tripodd.rules" "$pkgdir/usr/share/polkit-1/rules.d/sh.tripod.tripodd.rules"
}

package_tripod-app() {
	pkgdesc='Tripod tunnel client desktop app'
	depends=("tripod=$pkgver" gtk3 libepoxy wayland)

	local root
	root="$(_tarball_root)"
	install -d "$pkgdir/usr/lib" "$pkgdir/usr/bin" "$pkgdir/usr/share"
	cp -a "$root/lib/tripod-app" "$pkgdir/usr/lib/tripod-app"
	ln -s /usr/lib/tripod-app/tripod-app "$pkgdir/usr/bin/tripod-app"
	install -Dm644 "$srcdir/sh.tripod.app.desktop" "$pkgdir/usr/share/applications/sh.tripod.app.desktop"
	cp -a "$root/share/icons" "$pkgdir/usr/share/icons"
}
