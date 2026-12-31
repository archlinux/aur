# Maintainer: HurricanePootis <hurricanepootis@protonmail.com>
pkgname=balatro-save-editor
pkgver=1.0.3
pkgrel=1
pkgdesc="Save editor for Balatro"
arch=('any')
url="https://github.com/BurntToasters/balatro-save-editor-gui"
license=('MIT')
depends=('python-pywebview' 'bash' 'python' 'glib2' 'python-gobject' 'python-qtpy' 'pyside6' 'hicolor-icon-theme')
makedepends=('icoutils' 'gendesk')
source=("${pkgname}-${pkgver}.tar.gz::$url/archive/refs/tags/v${pkgver}.tar.gz"
	"app-id.patch")
sha256sums=('19df02fcfecade5b249c88184079208ee90d6ebefe0f7910cbc6c632bcc5aa2f'
            '837b8db88aa4bc6c2f8abc67b5cfe64eb8d607bdd0e910929982771a3f78cdf7')

prepare() {
	cd "$srcdir/$pkgname-gui-$pkgver"
	patch -Np1 < "${srcdir}/app-id.patch"
	cd "$srcdir"
	gendesk -n \
	--pkgname=${pkgname} \
	--pkgdesc="${pkgdesc}" \
	--comment="${pkgdesc}" \
	--name="Balatro Save Editor" \
	--exec=${pkgname} \
	--icon="${pkgname}" \
	--categories="Game"

}

package() {
	cd "$srcdir/$pkgname-gui-$pkgver"
	install -dm755 "${pkgdir}/usr/lib/${pkgname}"
	install -dm755 "${pkgdir}/usr/bin/"
	cp -a app run.py web "${pkgdir}/usr/lib/${pkgname}/"
	install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
	cat > "${pkgdir}/usr/bin/${pkgname}" <<EOF
#!/usr/bin/env bash
cd /usr/lib/${pkgname} || exit
QT_API=pyside6 python run.py "\$@"
EOF
	chmod 755 "${pkgdir}/usr/bin/${pkgname}"
	cd "$srcdir/$pkgname-gui-$pkgver/icon"
	icotool -x icon.ico
	_seq=1
	for _size in {256,128,64,48,32,16}
	do
		install -Dm644 icon_${_seq}_${_size}x${_size}x32.png "$pkgdir/usr/share/icons/hicolor/${_size}x${_size}/apps/${pkgname}.png"
		_seq=$((${_seq} +1))
	done
	install -Dm644 icon-linux.png "${pkgdir}/usr/share/icons/hicolor/512x512/apps/${pkgname}.png"
	install -Dm644 icon-mac.png "${pkgdir}/usr/share/icons/hicolor/1024x1024/apps/${pkgname}.png"
	install -Dm644 "$srcdir/${pkgname}.desktop" "$pkgdir/usr/share/applications/${pkgname}.desktop"
}
