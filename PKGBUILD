# Maintainer: zxp19821005 <zxp19821005 at 163 dot com>
# Contributor: Kevin Maris <aur@kmaris.net>
pkgname=devbox-bin
pkgver=0.23.3
pkgrel=1
pkgdesc="A command-line tool that lets you easily create isolated shells for development."
arch=(
	'aarch64'
	'armv7h'
	'i686'
	'x86_64'
)
url="https://www.jetify.com/devbox/"
_ghurl="https://github.com/jetify-com/devbox"
license=('Apache-2.0')
provides=("${pkgname%-bin}=${pkgver}")
conflicts=("${pkgname%-bin}")
depends=(
	'docker'
	'nix'
)
source_aarch64=("${pkgname%-bin}-${pkgver}-aarch64.tar.gz::${_ghurl}/releases/download/${pkgver}/${pkgname%-bin}_${pkgver}_linux_arm64.tar.gz")
source_armv7h=("${pkgname%-bin}-${pkgver}-armv7h.tar.gz::${_ghurl}/releases/download/${pkgver}/${pkgname%-bin}_${pkgver}_linux_armv7l.tar.gz")
source_i686=("${pkgname%-bin}-${pkgver}-i686.tar.gz::${_ghurl}/releases/download/${pkgver}/${pkgname%-bin}_${pkgver}_linux_386.tar.gz")
source_x86_64=("${pkgname%-bin}-${pkgver}-x86_64.tar.gz::${_ghurl}/releases/download/${pkgver}/${pkgname%-bin}_${pkgver}_linux_amd64.tar.gz")
sha256sums_aarch64=('c14dc65a06238b88888814d4d3045d0f5d23d1c66981a7bdf44ff1b488a5880e')
sha256sums_armv7h=('f3aea60aefdcb1eb8e63aa6a9f0dc828771e6d94b969eefd02460a83b497a7f6')
sha256sums_i686=('eda56d6629af960f25c8bcac4585e97f35055223f6acf2c423cd8832cab2ef2d')
sha256sums_x86_64=('abd8ce4f1553dbc53ba17846b3c95d85ef9c629e8ecc28959f5e6ded42a8db0f')
package() {
	install -Dm755 "${srcdir}/${pkgname%-bin}" -t "${pkgdir}/usr/bin"
	for _shell in bash fish zsh; do
		case ${_shell} in
			bash)	_dest="/usr/share/bash-completion/completions/${pkgname%-bin}" ;;
			fish)	[ -x /usr/bin/fish ] || continue
				_dest="/usr/share/fish/vendor.completions.d/${pkgname%-bin}.fish" ;;
			zsh)	[ -x /usr/bin/zsh ] || continue
				_dest="/usr/share/zsh/site-functions/_${pkgname%-bin}" ;;
		esac
		"${srcdir}/${pkgname%-bin}" completion "${_shell}" | install -Dm644 /dev/stdin "${pkgdir}${_dest}"
	done
}