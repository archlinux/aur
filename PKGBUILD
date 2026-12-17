# Maintainer: zxp19821005 <zxp19821005 at 163 dot com>
pkgname=xpipe-bin
_pkgname=XPipe
pkgver=25.4
pkgrel=1
pkgdesc="Access your entire server infrastructure from your local desktop."
arch=(
	'aarch64'
	'x86_64'
)
url="https://xpipe.io/"
_ghurl="https://github.com/xpipe-io/xpipe"
license=('Apache-2.0')
conflicts=("${pkgname%-bin}")
provides=("${pkgname%-bin}=${pkgver}")
depends=(
	'gtk3'
	'libx11'
	'alsa-lib'
	'ffmpeg4.4'
	'ffmpeg'
)
source=("${pkgname%-bin}.sh")
source_aarch64=("${pkgname%-bin}-${pkgver}-aarch64.deb::${_ghurl}/releases/download/${pkgver}/${pkgname%-bin}-installer-linux-arm64.deb")
source_x86_64=("${pkgname%-bin}-${pkgver}-x86_64.deb::${_ghurl}/releases/download/${pkgver}/${pkgname%-bin}-installer-linux-x86_64.deb")
sha256sums=('c12f8021fc72dc6378d9f80d7fb98053918811b360aa7b15a9b102b65d0bc698')
sha256sums_aarch64=('ae5714d7a5c46942569296ae67045b9251cb318f00f6f669db261d6e7b07d4cf')
sha256sums_x86_64=('59f26b6d15ab05c768e4ddaa3e7bfefe4ee92ad5721774e349264fb5b8d7cc4c')
_install_icons() {
	_search_dir="${1:-$srcdir}"; _app_name="${pkgname%-bin}"
	while IFS= read -r -d '' _icon; do
		_icon_ext=${_icon##*.}; _icon_size=scalable
		[[ $_icon_ext == png ]] && {
			_icon_size=$(od -An -tu4 --endian=big -j16 -N8 "$_icon" | awk '{print $1"x"$2}')
			[[ $_icon_size =~ ^[0-9]+x[0-9]+$ ]] || _icon_size=scalable
		}
		install -Dm644 "$_icon" "${pkgdir}/usr/share/icons/hicolor/${_icon_size}/apps/${_app_name}.${_icon_ext}"
	done < <(find "$_search_dir" $ -path '*icons/hicolor/*' -o -path '*/share/pixmaps/*' $ \
		-type f $ -name '*.png' -o -name '*.svg' $ -print0 2>/dev/null)
}
prepare() {
	sed -i -e "
		s/@appname@/${pkgname%-bin}/g
		s/@runname@/${pkgname%-bin}/g
	" "${srcdir}/${pkgname%-bin}.sh"
	bsdtar -xf "${srcdir}/data."*
	sed -i -e "
		s/^TryExec=.*/TryExec=\/usr\/lib\/${pkgname%-bin}\/bin\/${pkgname%-bin}d/g
		s/^Exec=.*/Exec=${pkgname%-bin}/g
		s/^Path=.*/Path=\/usr\/lib\/${pkgname%-bin}/g
	" "${srcdir}/opt/${pkgname%-bin}/${pkgname%-bin}.desktop"
}
package() {
	install -Dm755 "${srcdir}/${pkgname%-bin}.sh" "${pkgdir}/usr/bin/${pkgname%-bin}"
	install -Dm755 -d "${pkgdir}/usr/lib"
	cp -a "${srcdir}/opt/${pkgname%-bin}" "${pkgdir}/usr/lib"
	_install_icons
	install -Dm644 "${srcdir}/opt/${pkgname%-bin}/${pkgname%-bin}.desktop" -t "${pkgdir}/usr/share/applications"
	#install -Dm644 "${srcdir}/etc/bash_completion.d/${pkgname%-bin}" -t "${pkgdir}/usr/share/bash-completion/completions"
	#install -Dm644 "${srcdir}/usr/share/man/man1/"* -t "${pkgdir}/usr/share/man/man1"
}