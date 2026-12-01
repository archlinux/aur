# Maintainer: Jonas Geiler <aur@jonasgeiler.com>
# Maintainer: Rafael Baboni Dominiquini <rafaeldominiquini at gmail dot com>
pkgname=supercronic
# renovate: datasource=github-releases depName=aptible/supercronic
pkgver=0.2.52
pkgrel=1
pkgdesc='A crontab-compatible job runner, designed specifically to run in containers'
arch=(aarch64 arm armv6h armv7h i686 pentium4 riscv64 x86_64)
url='https://github.com/aptible/supercronic'
license=(MIT)
provides=(${pkgname})
makedepends=(
	git # Sources
	go  # Build
)
conflicts=(
	${pkgname}-bin
	${pkgname}-git
)
options=(
	!strip     # Stripping symbols would break the output binary
	!emptydirs # Remove empty directories from package because why not
)
source=("${pkgname}::git+https://github.com/aptible/${pkgname}.git#tag=v${pkgver}")
b2sums=('338653715d763e9d3e1d20a61342aea1e3c5dfbd6d46c5c1659d3bf1b5278162e6de9d937d2d37f6da35d64586c8bc99bad709a2db291b4a55b29af587f2e9b6')

build() {
	export GOPATH="${srcdir}/gopath/"
	export CGO_ENABLED=0

	cd "${srcdir}/${pkgname}/"
	go build \
		-trimpath \
		-mod=readonly \
		-modcacherw \
		-ldflags "-X main.Version=v${pkgver}"
}

check() {
	"${srcdir}/${pkgname}/${pkgname}" -version
}

package() {
	install -Dm755 \
		"${srcdir}/${pkgname}/${pkgname}" \
		"${pkgdir}/usr/bin/${pkgname}"
	install -Dm644 \
		"${srcdir}/${pkgname}/README.md" \
		"${pkgdir}/usr/share/doc/${pkgname}/README.md"
	install -Dm644 \
		"${srcdir}/${pkgname}/LICENSE.md" \
		"${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
