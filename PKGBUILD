# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_pkgauthor=ChausseBenjamin
_pkgname=termpicker
pkgname=${_pkgname}-bin
pkgver=1.5.3
pkgrel=1
pkgdesc="A color picker for the terminal"
arch=('x86_64' 'i686' 'aarch64')
_barch=('x86_64' 'i386' 'arm64')
url="https://github.com/${_pkgauthor}/${_pkgname}"
_urlraw="https://raw.githubusercontent.com/${_pkgauthor}/${_pkgname}/v${pkgver}"
license=('Beerware')

provides=("${_pkgname}")
conflicts=("${_pkgname}")
optdepends=(
  'wl-clipboard: clipboard support on wayland'
  'xsel: clipboard support on X11'
)

options=(!strip)

source=("LICENSE-${pkgver}::${_urlraw}/LICENSE"
        "README-${pkgver}.md::${_urlraw}/README.md")
source_x86_64=("${url}/releases/download/v${pkgver}/${_pkgname}_Linux_${_barch[0]}.tar.gz")
source_i686=("${url}/releases/download/v${pkgver}/${_pkgname}_Linux_${_barch[1]}.tar.gz")
source_aarch64=("${url}/releases/download/v${pkgver}/${_pkgname}_Linux_${_barch[2]}.tar.gz")

sha256sums=('bf9abdea4e804279ff552c3d4f25d3dc82463760f999bf2b26960f8788debad8'
            '7ecc0b6a3d683fb0786377519eef6d78f8da2812774737ccd08797634130c499')
sha256sums_x86_64=('7174d979a3b8b6c67923d1fb0f3c1c005bdc3de4821b481c5cae991e341e9568')
sha256sums_i686=('3d3835fdbe98a840acd617dfa35586ceb3eec136adfa10a6a7ec9d3fcc15c02f')
sha256sums_aarch64=('878e2fd8944b74acb36088289147e577258e175cd6205dadd70c2d7fc5012aa2')


package() {
	cd "${srcdir}/" || exit

	install -Dm755 "${_pkgname}" "${pkgdir}/usr/bin/${_pkgname}"

	install -Dm644 "LICENSE-${pkgver}" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"

	install -Dm644 "README-${pkgver}.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"
}
