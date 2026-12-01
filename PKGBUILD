# Maintainer: Jonas Geiler <aur@jonasgeiler.com>
# Maintainer: Rafael Baboni Dominiquini <rafaeldominiquini at gmail dot com>
pkgname=supercronic-bin
# renovate: datasource=github-releases depName=aptible/supercronic
pkgver=0.2.52
pkgrel=1
pkgdesc='A crontab-compatible job runner, designed specifically to run in containers'
arch=(aarch64 armv7h i686 x86_64)
url='https://github.com/aptible/supercronic'
license=(MIT)
provides=(${pkgname%-bin})
conflicts=(
	${pkgname%-bin}
	${pkgname%-bin}-git
)
options=(
	!strip     # Stripping symbols would break the binary
	!emptydirs # Remove empty directories from package because why not
)
source=("${pkgname}-${pkgver}.LICENSE::https://raw.githubusercontent.com/aptible/supercronic/refs/tags/v${pkgver}/LICENSE.md"
		"${pkgname}-${pkgver}.README.md::https://raw.githubusercontent.com/aptible/supercronic/refs/tags/v${pkgver}/README.md")
source_aarch64=("${pkgname}-${pkgver}-aarch64::https://github.com/aptible/supercronic/releases/download/v${pkgver}/supercronic-linux-arm64")
source_armv7h=("${pkgname}-${pkgver}-armv7h::https://github.com/aptible/supercronic/releases/download/v${pkgver}/supercronic-linux-arm")
source_i686=("${pkgname}-${pkgver}-i686::https://github.com/aptible/supercronic/releases/download/v${pkgver}/supercronic-linux-386")
source_x86_64=("${pkgname}-${pkgver}-x86_64::https://github.com/aptible/supercronic/releases/download/v${pkgver}/supercronic-linux-amd64")
b2sums=('a6b6216404b1faba0feec03f5948ee5f3663288afdce33c63c159dd964f24e29197943d38c7288d446ee328e2553952dada226a41326387f2d21cca4a3b928c5'
        '696ba36fa0e26ca7d06fe4764acd4999572f3d9e26542e9bf875b3acaef19f52e76a7e0c9b66bf33a8657a20562e6d8a5f2947dd8cddfd032b0063158dd2f07c')
b2sums_aarch64=('7c1e1c0d8651495a773cf38ee216529cc33209c4bd0a8ae44218e4e90bfc2de7b7d82d5f276025bf552eb6a54ab817933407f6e77d6245c5064749b3e421a502')
b2sums_armv7h=('db12330746c791bea1eb1fbcc470e17bed571f622ea81777e77d6bf181e5b54ef7bdef4356ac3260480cb23d85b1ff5a4a7e9d707bb481d531d2d58fb5f48549')
b2sums_i686=('af13bcccb36868498af8a065f59b4cd611c17f51fc68ab79c702f49085b4e63f6c9e1fb5ebbd61a52adf11aba4886cfb55982f33848990cd3bbf8c99bb085a17')
b2sums_x86_64=('c4fb7439d48d79b487e6de289062da9c091ebfcfc9fd9d6f4b097e39d01f927d532d05c45d4ae22f4e3157d96e968d9e36f718cde67617606cd0e5fe573d52dc')

package() {
	install -Dm755 \
		"${srcdir}/${pkgname}-${pkgver}-${CARCH}" \
		"${pkgdir}/usr/bin/${pkgname%-bin}"
	install -Dm644 \
		"${srcdir}/${pkgname}-${pkgver}.README.md" \
		"${pkgdir}/usr/share/licenses/${pkgname}/README.md"
	install -Dm644 \
		"${srcdir}/${pkgname}-${pkgver}.LICENSE" \
		"${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
