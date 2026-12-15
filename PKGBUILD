# Maintainer: zxp19821005 <zxp19821005 at 163 dot com>
pkgname=vfox-bin
pkgver=1.1.1
pkgrel=2
pkgdesc="A cross-platform and extendable version manager with support for Java, Node.js, Golang, Python, Flutter, .NET & more."
arch=(
	'aarch64'
	'armv7h'
	'i686'
	'x86_64'
)
url="https://vfox.dev"
_ghurl="https://github.com/version-fox/vfox"
license=('Apache-2.0')
provides=("${pkgname%-bin}=${pkgver}")
conflicts=("${pkgname%-bin}")
depends=(
	'bash'
)
optdepends=(
	'zsh'
)
source_aarch64=("${pkgname%-bin}-${pkgver}-aarch64.rpm::${_ghurl}/releases/download/v${pkgver}/${pkgname%-bin}_${pkgver}_linux_aarch64.rpm")
source_armv7h=("${pkgname%-bin}-${pkgver}-armv7h.rpm::${_ghurl}/releases/download/v${pkgver}/${pkgname%-bin}_${pkgver}_linux_armv7.rpm")
source_i686=("${pkgname%-bin}-${pkgver}-i686.rpm::${_ghurl}/releases/download/v${pkgver}/${pkgname%-bin}_${pkgver}_linux_i386.rpm")
source_x86_64=("${pkgname%-bin}-${pkgver}-x86_64.rpm::${_ghurl}/releases/download/v${pkgver}/${pkgname%-bin}_${pkgver}_linux_x86_64.rpm")
sha256sums_aarch64=('b50275e1166129d263e490608d7b92dbc40215f96c72c9f95a462d2482932dc3')
sha256sums_armv7h=('3a20cd09dc1d2a08f7b46bae35b6c1e72d21afd2d2cedb2227a96388b6045815')
sha256sums_i686=('ae06d256c1e98f93954e63faff01db11fdd2638e433ad36a21997e88b051166c')
sha256sums_x86_64=('66f4472e03728fc279c454b640383fd08d20eec751c51cdeabcf9535eab48b4d')
package() {
	install -Dm755 "${srcdir}/usr/bin/${pkgname%-bin}" -t "${pkgdir}/usr/bin"
	install -Dm644 "${srcdir}/usr/share/bash-completion/completions/${pkgname%-bin}" -t "${pkgdir}/usr/share/bash-completion/completions"
	[ -f "/usr/bin/zsh" ] && install -Dm644 "${srcdir}/usr/share/zsh/site-functions/_${pkgname%-bin}" -t "${pkgdir}/usr/share/zsh/site-functions" || true
}