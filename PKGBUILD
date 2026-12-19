# Maintainer: Alexander Schnaidt <alexander.schnaidt@mailbox.org>
# Contributor: blackleg <blackleg@openmailbox.org>

pkgname=xplane-sdk-devel
_pkgver="4.4.0-r2"
pkgver="${_pkgver//-/}"
pkgrel=1
pkgdesc="X-Plane SDK"
url="https://developer.x-plane.com/sdk/"
arch=("any")
license=(LicenseRef-xplane-sdk)
source=("https://github.com/X-Plane/xpsdk/releases/download/xpsdk_"$_pkgver"/XPSDK"${_pkgver//\./}".zip")
sha256sums=('f27e8b5cd9d07d9c907709380fefe9f12b3d8a650855400bba7026ffbc3a4a74')

package() {
	cd "$srcdir/SDK/CHeaders"
	
	install -d -m755 "$pkgdir"/usr/include/xplane_sdk/{Widgets,Wrappers,XPLM}
	install -d -m755 "$pkgdir"/usr/share/licenses/${pkgname}

	install -D -m644 ./Widgets/*  "$pkgdir"/usr/include/xplane_sdk/Widgets
	install -D -m644 ./Wrappers/* "$pkgdir"/usr/include/xplane_sdk/Wrappers
	install -D -m644 ./XPLM/*     "$pkgdir"/usr/include/xplane_sdk/XPLM

	install -m644 "$srcdir"/SDK/license.txt "$pkgdir"/usr/share/licenses/${pkgname}/LICENSE
}
