# Maintainer: zxp19821005 <zxp19821005 at 163 dot com>
_pkgname=butterfly
pkgname="linwood-${_pkgname}-bin"
_debname="dev.linwood.${_pkgname}"
pkgver=2.6.5
pkgrel=1
pkgdesc="Powerful, minimalistic, cross-platform, opensource note-taking app."
arch=(
	'aarch64'
	'x86_64'
)
url="https://docs.butterfly.linwood.dev/"
_ghurl="https://github.com/LinwoodDev/Butterfly"
license=(
	'AGPL-3.0-only'
	'CC-BY-4.0'
	'Apache-2.0'
)
provides=("${pkgname%-bin}=${pkgver}")
conflicts=("${pkgname%-bin}")
depends=(
	'gtk3'
	'at-spi2-core'
	'libsecret'
)
source=(
	"LICENSE-${pkgver}::https://raw.githubusercontent.com/LinwoodDev/Butterfly/v${pkgver}/LICENSE"
	"${pkgname%-bin}.sh"
)
source_aarch64=("${pkgname%-bin}-${pkgver}-aarch64.deb::${_ghurl}/releases/download/v${pkgver}/${pkgname%-bin}-linux-arm64.deb")
source_x86_64=("${pkgname%-bin}-${pkgver}-x86_64.deb::${_ghurl}/releases/download/v${pkgver}/${pkgname%-bin}-linux-x86_64.deb")
sha256sums=('8486a10c4393cee1c25392769ddd3b2d6c242d6ec7928e1414efff7dfb2f07ef'
            'a46613b6df5ea182d243b68fa5ed3df97f307cf9d81788c9ff4c0e1d6f671dfe')
sha256sums_aarch64=('c26a77935a08ecd623668c9341f72d8e252bb4aac737ca63f27f01c83f5a3d9a')
sha256sums_x86_64=('e1c510f84577f3f980a9693c204c545d69d2cd104e1969a325fd96274acfb819')
makedepends+=('imagemagick')
_generate_icons() {
	_src="${srcdir}/usr/bin/data/flutter_assets/images/logo.png"
	_dir="${pkgdir}/usr/share/icons/hicolor"
	_max=$(magick identify -format '%w' "${_src}[0]") || return 1
	[[ "${_src}" == *.svg ]] && install -Dm644 "${_src}" "${_dir}/scalable/apps/${pkgname%-bin}.svg"
	for _size in 16 22 24 32 48 64 96 128 192 256 512 1024; do
		(( _size <= _max )) || continue
		install -d "${_dir}/${_size}x${_size}/apps"
		magick "${_src}[0]" -background none -filter Lanczos -resize "${_size}x${_size}^" \
			-gravity center -extent "${_size}x${_size}" -strip \
			-define png:compression-level=9 "${_dir}/${_size}x${_size}/apps/${pkgname%-bin}.png"
	done
}
prepare() {
	sed -i -e "
		s/@appname@/${pkgname%-bin}/g
		s/@runname@/${_pkgname}/g
	" "${srcdir}/${pkgname%-bin}.sh"
	bsdtar -xf "${srcdir}/data."*
	sed -i -e "
		s/^Exec=.*/Exec=${pkgname%-bin} %f/g
		s/^Icon=.*/Icon=${pkgname%-bin}/g
	" "${srcdir}/usr/share/applications/${_debname}.desktop"
	sed -i "s/${_debname}/${pkgname%-bin}/g" "${srcdir}/usr/share/metainfo/${_debname}.appdata.xml"
	sed -i "s/${_debname}/${pkgname%-bin}/g" "${srcdir}/usr/share/mime/packages/${_debname}.xml"
}
package() {
	install -Dm755 "${srcdir}/${pkgname%-bin}.sh" "${pkgdir}/usr/bin/${pkgname%-bin}"
	install -Dm755 -d "${pkgdir}/usr/lib"
	cp -a "${srcdir}/usr/bin/." "${pkgdir}/usr/lib"
	_generate_icons
	install -Dm644 "${srcdir}/usr/share/applications/${_debname}.desktop" "${pkgdir}/usr/share/applications/${pkgname%-bin}.desktop"
	install -Dm644 "${srcdir}/usr/share/metainfo/${_debname}.appdata.xml" "${pkgdir}/usr/share/metainfo/${pkgname%-bin}.appdata.xml"
	install -Dm644 "${srcdir}/usr/share/mime/packages/${_debname}.xml" "${pkgdir}/usr/share/mime/packages/${pkgname%-bin}.xml"
	install -Dm644 "${srcdir}/LICENSE-${pkgver}" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}