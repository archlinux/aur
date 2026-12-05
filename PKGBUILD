# Maintainer: walldmtd

pkgname=breezex-cursor-theme-proportional
pkgver=2.0.1
pkgrel=1
pkgdesc="Patched version of ful1e5/BreezeX_Cursor with proper sizing and pixel alignment"
arch=('any')
url="https://github.com/walldmtd/BreezeX_Cursor"
license=('GPL-3.0-or-later')
depends=()
makedepends=()
provides=('breezex-cursor-theme')
source=("${url}/releases/download/v${pkgver}/BreezeX-Light.tar.xz"
	"${url}/releases/download/v${pkgver}/BreezeX-Dark.tar.xz"
	"${url}/releases/download/v${pkgver}/BreezeX-Black.tar.xz")
b2sums=('3236493bdac789437acd1cada2bb3d2857fe6833f81fab88fdfe919d7f54149a2b98d38b4553ac609e7602d479a0208ac755a3310c869c21d3b92d68f7794483'
	'dbd8a86fb2c8d059f878c30c3d14b77396240979cc5fde9237843c303fbf0e56f80274f532506ce2add3bdb7a8b1a89e4478387dff0c8d9f071ed271c0191ccf'
	'16c0af3bf56bcec958f384e39f3a1a8839a9d275415837540154b50955c58cfea7e32072289387d04c91c79ec7d36df3facb0518eea2c07b548857e6d78a1d7d')
package() {
	install -d "${pkgdir}/usr/share/icons"
	cp -r BreezeX-{Dark,Light,Black} "${pkgdir}/usr/share/icons"
	find ${pkgdir} -type f -exec chmod 644 {} \;
	find ${pkgdir} -type d -exec chmod 755 {} \;
}
