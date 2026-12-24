# Maintainer: mapleafgo <mapleafgo@163.com>
pkgname=mqttx-appimage
pkgver=1.14.1
pkgrel=1
pkgdesc="A Powerful and All-in-One MQTT 5.0 client toolbox for Desktop, CLI and WebSocket."
arch=('x86_64' 'aarch64')
url="https://github.com/emqx/MQTTX"
license=('Apache 2.0')
_electron=electron39
depends=("$_electron")
conflicts=('mqttx-bin'
		'mqttx-git'
		'mqttx-clean-bin')
source_x86_64=(${pkgname}-${pkgver}-x86_64.AppImage::https://github.com/emqx/MQTTX/releases/download/v${pkgver}/MQTTX-${pkgver}.AppImage)
source_aarch64=(${pkgname}-${pkgver}-aarch64.AppImage::https://github.com/emqx/MQTTX/releases/download/v${pkgver}/MQTTX-${pkgver}-arm64.AppImage)
_install_path="/opt/mqttx"
_app="${pkgname}-${pkgver}-${CARCH}.AppImage"

package() {
	local appdir="${srcdir}/squashfs-root"
	rm -rf "$appdir"

	chmod +x "${srcdir}/${_app}" && "${srcdir}/${_app}" --appimage-extract >/dev/null
	sed -i 's|^Exec=.*|Exec=/usr/bin/mqttx %U|' "$appdir/mqttx.desktop"

	install -dm755 "${pkgdir}/${_install_path}/resources" "${pkgdir}/usr/share/icons" "${pkgdir}/usr/bin"
	cp -r "$appdir/resources/." "${pkgdir}/${_install_path}/resources/"
	cp -r "$appdir/usr/share/icons/." "${pkgdir}/usr/share/icons/"
	chmod -R a+rX "${pkgdir}/${_install_path}" "${pkgdir}/usr/share/icons"
	install -Dm644 "$appdir/mqttx.desktop" "${pkgdir}/usr/share/applications/mqttx.desktop"

	cat > "${pkgdir}/usr/bin/mqttx" <<EOF
#!/bin/sh
exec ${_electron} "${_install_path}/resources/app.asar" "\$@"
EOF
	chmod 755 "${pkgdir}/usr/bin/mqttx"
}
sha256sums_x86_64=('86f95c6d5b1c8c73509fc4237ff03b0ca1f93faf4e68204707c8f1688f05f1f7')
sha256sums_aarch64=('ed3b6b5bbcea871a18ee6dd3d8e0784d1c5ce9c60df749d138d58580455066a0')
