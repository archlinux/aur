# Maintainer: zxp19821005 <zxp19821005 at 163 dot com>
# Contributor: Klaus Alexander Seiﬆrup <klaus@seistrup.dk>
pkgname=fuzzynote-bin
_shortname=fzn
pkgver=0.53.0
pkgrel=1
pkgdesc='Terminal-based, hyper-fast, CRDT-backed, collaborative note-taking tool'
arch=(
	'aarch64'
	'x86_64'
)
url='https://github.com/Sambigeara/fuzzynote'
license=('AGPL-3.0-only')
provides=("${pkgname%-bin}=${pkgver}")
conflicts=("${pkgname%-bin}")
source_aarch64=("${pkgname%-bin}-${pkgver}-aarch64.tar.gz::${url}/releases/download/v${pkgver}/${_shortname}-aarch64-unknown-linux-musl.tar.gz")
source_x86_64=("${pkgname%-bin}-${pkgver}-x86_64.tar.gz::${url}/releases/download/v${pkgver}/${_shortname}-x86_64-unknown-linux-musl.tar.gz ")
sha256sums_aarch64=('ff2016b53f46a08a760d4f38fa96906ec96960e94c7b0c9f8d1271f9cb9738fe')
sha256sums_x86_64=('eaf166c5d8eb66fe5f29cfd3076919c6b5d99548226ed8950fa54f2d3ba122da')
_get_app_dir() {
	find "${srcdir}" -type f -name "${_shortname}" -printf '%h\n' 2>/dev/null
}
package() {
	install -Dm755 "$(_get_app_dir)/${_shortname}" -t "${pkgdir}/usr/bin"
	install -Dm644 "$(_get_app_dir)/README.md" -t "${pkgdir}/usr/share/doc/${pkgname%-bin}"
}