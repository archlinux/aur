# Maintainer: zxp19821005 <zxp19821005 at 163 dot com>
_appname=qingjian
pkgname="fcitx5-${_appname}-bin"
pkgver=0.4.1
pkgrel=2
pkgdesc="青简输入法 Linux/Fcitx5 官方支持版（Rust Server + Fcitx5 插件 + 设置程序 + 离线数据模型）"
arch=('x86_64')
url="https://qingjian.app"
_gturl="https://gitee.com/qingjian-team/qingjian"
_glurl="https://gitlab.com/qingjian-team/qingjian"
_ghurl="https://github.com/qingjian-team/qingjian"
license=('GPL-3.0-or-later')
conflicts=("${pkgname%-bin}")
provides=("${pkgname%-bin}=${pkgver}")
depends=(
	'fcitx5'
	'openssl-3'
	'hicolor-icon-theme'
	'glibc'
	'fcitx5-gtk'
	'fcitx5-qt'
	'fcitx5-configtool'
)
options=('!strip')
source=(
	"${pkgname%-bin}-${pkgver}-x86_64.AppImage::${_ghurl}/releases/download/v${pkgver}/${_appname}-${pkgver}-linux-${CARCH}.AppImage"
	"${_appname}-settings.desktop"
	"${_appname}-server.service"
)
sha256sums=('19bf02f6d5957b0c9be76f087d954ee05c801dbd3833d1abf1ea0ba9ff26770d'
            '9d3f600a7a13aba120a8e7025547ba8f32bbd41916175ac31450404ca3d5e205'
            'b543cdc876b02e14602fb84399afbcd1a57add840b10d8b1ce532099ad8b3516')
install="${pkgname%-bin}.install"
prepare() {
	chmod +x "${srcdir}/${pkgname%-bin}-${pkgver}-${CARCH}.AppImage"
	rm -rf "${srcdir}/squashfs-root"
	"${srcdir}/${pkgname%-bin}-${pkgver}-${CARCH}.AppImage" --appimage-extract > /dev/null
}
package() {
	local _root="${srcdir}/squashfs-root"
	install -d "${pkgdir}/usr/share/${_appname}" "${pkgdir}/usr/share/icons"
	install -Dm755 "${_root}/usr/bin/${_appname}-linux-server" -t "${pkgdir}/usr/bin"
	install -Dm755 "${_root}/usr/bin/${_appname}-settings" -t "${pkgdir}/usr/bin"
	cp -a "${_root}/usr/share/${_appname}/resources" "${pkgdir}/usr/share/${_appname}/"
	cp -a "${_root}/usr/share/icons/hicolor" "${pkgdir}/usr/share/icons/"
	install -Dm644 "${_root}/usr/share/licenses/${_appname}/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
	install -Dm644 "${_root}/usr/share/licenses/${_appname}/LICENSE-CNS11643.txt" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE-CNS11643.txt"
	install -Dm755 "${_root}/usr/lib/fcitx5/${_appname}.so" "${pkgdir}/usr/lib/fcitx5/${_appname}.so"
	install -Dm644 "${_root}/usr/share/fcitx5/addon/${_appname}.conf" -t "${pkgdir}/usr/share/fcitx5/addon"
	install -Dm644 "${_root}/usr/share/fcitx5/inputmethod/${_appname}.conf" -t "${pkgdir}/usr/share/fcitx5/inputmethod"
	install -Dm644 "${srcdir}/${_appname}-settings.desktop" -t "${pkgdir}/usr/share/applications"
	install -Dm644 "${srcdir}/${_appname}-server.service" -t "${pkgdir}/usr/lib/systemd/user"
	install -d "${pkgdir}/usr/lib/systemd/user-preset"
	printf 'enable %s-server.service\n' "${_appname}" >"${pkgdir}/usr/lib/systemd/user-preset/50-${_appname}.preset"
}