# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_gitauthor=picogeeks
_gitname=blip
_appname=${_gitname}
pkgname=${_appname}-bin
pkgdesc="A lightweight internet speed test utility (TUI & command), written in Rust."

pkgver=0.8.1
pkgrel=1
_gitversion=v${pkgver}

arch=('x86_64' 'aarch64')
_barch=('linux-x86_64' 'linux-aarch64')

_ghurl="https://github.com/${_gitauthor}/${_gitname}"
_ghurlraw="https://raw.githubusercontent.com/${_gitauthor}/${_gitname}/${_gitversion}"
url=${_ghurl}

license=('MIT')

provides=("${_appname}")
conflicts=("${pkgname%-bin}")

depends=('glibc' 'libgcc')

options=('!strip')

source=("MAN-${pkgver}.1::${_ghurlraw}/man/${_appname}.1"
		"README-${pkgver}.md::${_ghurlraw}/README.md"
		"LICENSE-${pkgver}::${_ghurlraw}/LICENSE")
source_x86_64=("${_appname}-${arch[0]}-${pkgver}::${_ghurl}/releases/download/${_gitversion}/${_appname}-${_barch[0]}")
source_aarch64=("${_appname}-${arch[1]}-${pkgver}::${_ghurl}/releases/download/${_gitversion}/${_appname}-${_barch[1]}")
sha256sums=('a1d289d4135277f1011eac6c98b705556c7e097f5410cbb8caa3b4d1f95cb2ba'
            '5e488e0c29b28d18df7027f4dd30bc65ac48e3dd949e79830d8c1cb4cb8cf9e6'
            '1af83de9d86d0c51a0db2443bf3b66cc3e8bb87f849b40b5ef019c37d53c24f6')
sha256sums_x86_64=('d2c1b5515c028b58c75eae1fced299ef8882fd392454c4e25bd3b15229841259')
sha256sums_aarch64=('badaae6ee031040f4e24894ead6ec71b387f6672254ec256bfdaf924ed8dc307')


package() {
	cd "${srcdir}/" || exit

	install -Dm755 "${_appname}-${CARCH}-${pkgver}" "${pkgdir}/usr/bin/${_appname}"

	install -Dm644 "MAN-${pkgver}.1" "${pkgdir}/usr/share/man/man1/${_appname}.1"

	install -Dm644 "README-${pkgver}.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"

	install -Dm644 "LICENSE-${pkgver}" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
