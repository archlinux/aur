# Maintainer: Patrick Northon <northon_patrick3@yahoo.ca>

pkgname=rivulet-engine
pkgver=0.38.2
pkgrel=1
pkgdesc='Fast, IPv6-capable, pure-Go streaming server for Rivulet and other Stremio-compatible clients.'
url='https://github.com/rivulet-kodi/rivulet-engine'
license=('MIT')
depends=('glibc')
makedepends=('go')
optdepends=(
	'ffmpeg: Transcoding support'
	'yt-dlp: Youtube support'
)
arch=('x86_64')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('6be5550f5e4ee2d185cc90788b375eccadcafbfabb663ebeaf088133db6cfe8f')
backup=('etc/rivulet-engine/rivulet-engine.env')

_srcdir="${pkgname}-${pkgver}"

build() {
	cd "${_srcdir}"

	export CGO_CPPFLAGS="${CPPFLAGS}"
	export CGO_CFLAGS="${CFLAGS}"
	export CGO_CXXFLAGS="${CXXFLAGS}"

	go build -v \
		-trimpath \
		-buildmode=pie \
		-mod=readonly \
		-modcacherw \
		-ldflags "-linkmode external -extldflags \"${LDFLAGS}\" -X main.buildVersion=${pkgver}" \
		-o "${srcdir}/${pkgname}" \
		"./cmd/${pkgname}"
}

package() {
	install -Dm755 "${pkgname}" -t "${pkgdir}/usr/bin"

	cd "${_srcdir}"
	install -Dm644 "deploy/systemd/${pkgname}.service" -t "${pkgdir}/usr/lib/systemd/user"
	install -Dm644 "deploy/systemd/${pkgname}.env" -t "${pkgdir}/etc/rivulet-engine"

}
