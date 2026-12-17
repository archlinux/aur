# Maintainer: BrLi <brli at chakralinux.org>

pkgname=ublacklist
pkgver=10.1.2
pkgrel=1
pkgdesc="uBlackList prevents the sites you specify from appearing in search engines' results."
arch=('any')
url="https://github.com/iorate/ublacklist"
license=('MIT')
source=("${url}/releases/download/v${pkgver}/chrome.zip")
b2sums=('d23661e0e02cc69c8c78ab4787c4510e1bbb720e9730ed99a911376a271611cd39ce85b36e19f98aeb08a0e7f5173ee2fe33abc2a438fddf24f03658886a293f')

package() {
	cd "$srcdir"

	# create install dir
	install -dm755 "$pkgdir/usr/lib/${pkgname}"

	# install extension files
	cp -a icons manifest.json pages scripts third-party-notices.txt _locales "$pkgdir/usr/lib/${pkgname}"
}
