# Maintainer: zxp19821005 <zxp19821005 at 163 dot com>
# Contributor: Kevin Maris <aur@kmaris.net>
pkgname=devbox-bin
pkgver=0.23.1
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
sha256sums_aarch64=('6700ebc1a050cd8fd9c86cb8cb4230f805abf468dba8d68ce9ee88bd93dfc6fb')
sha256sums_armv7h=('66686f86bf4ee419c9f076ce6e9f7865e4f4a8097824ba0662809845e7a59aae')
sha256sums_i686=('7ea7af4585fc2eae91405ced03a7554c9f533772ebe0fe45fac210d4e8a0dd12')
sha256sums_x86_64=('f0b065baf8f49ab06ff6cd169777353fbc577d5eaa6e3150782512f13be996a7')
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