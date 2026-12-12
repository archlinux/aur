# Maintainer: aeris <aeris+aur@imirhil.fr>
pkgname=website-auditing-tool
pkgver=3.0.1
pkgrel=2
gitversion=$pkgver
pkgdesc="Tool to collect evidence, analyse them and generate reports regarding trackers that are being used by websites. It is intended to be used to facilitate website inspections."
arch=(any)
url="https://code.europa.eu/edpb/website-auditing-tool"
license=(EUPL-1.2)
depends=()
makedepends=(patch git nodejs npm typescript)
source=(
	"website-auditing-tool::git+https://code.europa.eu/edpb/website-auditing-tool.git/#tag=$gitversion"
	electron-disable-deb.patch
	tsc-fix.patch
	"$pkgname.desktop"
)
sha256sums=('59b949080849ccbfdf9cc6030c148a4996029a3e8e951b32538bfc5b3c29dc0e'
            'fbc179bf6c71afdba68cf342978210198e690fd724f7566e057433189c91e558'
            'e4933525c0c13801f26c8810328f4950eac1d243c91d0dd7782ecd01c88630fc'
            '6e7c6ee07e476996b72e9ad51dbe5d8515c2be853204b1d35bd83d857fe19392')

prepare() {
	cd "$srcdir/$pkgname"
	for i in "$srcdir"/*.patch; do
		patch -p 1 < "$i"
	done
}

build() {
	cd "$srcdir/$pkgname"
	npm install
	npm run electron:linux
}

package() {
	cd "$srcdir/$pkgname/releases/linux-unpacked/"
	install -Dm 755 website-audit -t "$pkgdir/opt/$pkgname/"
	install -Dm 644 chrome_100_percent.pak icudtl.dat libffmpeg.so resources.pak v8_context_snapshot.bin -t "$pkgdir/opt/$pkgname/"
	install -Dm 644 resources/app.asar -t "$pkgdir/opt/$pkgname/resources/"

	cd "$srcdir/$pkgname/resources/icons/"
	for res in 16 32 128 256 512; do
		res="${res}x${res}"
		[ -f "icon_$res.png" ] && install -Dm 644 "icon_$res.png" "$pkgdir/usr/share/icons/hicolor/$res/apps/$pkgname.png"
		[ -f "icon_$res@2x.png" ] && install -Dm 644 "icon_$res@2x.png" "$pkgdir/usr/share/icons/hicolor/$res@2/apps/$pkgname.png"
	done

	install -Dm 644 "$srcdir/$pkgname.desktop" -t "$pkgdir/usr/share/applications/"
	install -Dm 644 "$srcdir/$pkgname/LICENSES/$license.txt" "$pkgdir/usr/share/licences/$pkgname/LICENSE"
}
