# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_gitauthor=l1a
_gitname=rusticprofile
_appname=${_gitname}
pkgname=${_appname}-bin
pkgdesc="A local, per-machine scheduler and orchestrator for rustic backups"

pkgver=0.2.74
pkgrel=1
_gitversion=v${pkgver}

arch=('x86_64' 'aarch64')
_barch=('linux-x86_64' 'linux-arm64')

_ghurl="https://github.com/${_gitauthor}/${_gitname}"
_ghurlraw="https://raw.githubusercontent.com/${_gitauthor}/${_gitname}/${_gitversion}"
url=${_ghurl}

license=('GPL-3.0-or-later')

provides=("${_appname}")
conflicts=("${pkgname%-bin}")

depends=('rustic')

options=('!strip')

source=("MAN-${pkgver}.1::${_ghurl}/releases/download/${_gitversion}/${_appname}.1"
		"README-${pkgver}.md::${_ghurlraw}/README.md"
		"LICENSE-${pkgver}::${_ghurlraw}/LICENSE")
source_x86_64=("${_appname}-${arch[0]}-${pkgver}::${_ghurl}/releases/download/${_gitversion}/${_appname}-${_barch[0]}")
source_aarch64=("${_appname}-${arch[1]}-${pkgver}.tgz::${_ghurl}/releases/download/${_gitversion}/${_appname}-${_barch[1]}")
sha256sums=('a0d21b95a6e161e8c1d1cd7e6d4e812c561764cace036edbdaa966b8e4fcef8f'
            '23d2ad3f80cdcc8c0e606651aefa6974806140dd29b685590674cce560e94faf'
            '6fe6924db6bab24465d56e32e1705163d91fa151fb8db6328a0f23404cf1e3e2')
sha256sums_x86_64=('18720a8e72372754ddc0734bdb1cecb5dbb35ac60ebd75bd966126da6a9f8db6')
sha256sums_aarch64=('8eb865ba8475ae3118dd8f9e5b81274f5531f7534528e0a7f16b1d4bf805d033')


prepare() {
	cd "${srcdir}/" || exit

	mkdir -p "./bin"

	mv "./${_appname}-${CARCH}-${pkgver}" "./bin/${_appname}" && chmod +x "./bin/${_appname}"

	mkdir -p "./man"

	mv "MAN-${pkgver}.1" "./man/${_appname}.1"
}

build() {
	cd "${srcdir}/" || exit

	mkdir -p "./completions"

	"./bin/${_appname}" --completions zsh > "./completions/${_appname}.zsh"
	"./bin/${_appname}" --completions bash > "./completions/${_appname}.bash"
	"./bin/${_appname}" --completions fish > "./completions/${_appname}.fish"
	"./bin/${_appname}" --completions nushell > "./completions/${_appname}.nushell"
}

package() {
	cd "${srcdir}/" || exit

	install -Dm755 "bin/${_appname}" "${pkgdir}/usr/bin/${_appname}"

	install -Dm644 "man/${_appname}.1" "${pkgdir}/usr/share/man/man1/${_appname}.1"

	install -Dm644 "completions/${_appname}.zsh" "${pkgdir}/usr/share/zsh/site-functions/_${_appname}"
	install -Dm644 "completions/${_appname}.bash" "${pkgdir}/usr/share/bash-completion/completions/${_appname}"
	install -Dm644 "completions/${_appname}.fish" "${pkgdir}/usr/share/fish/vendor_completions.d/${_appname}.fish"
	install -Dm644 "completions/${_appname}.nushell" "${pkgdir}/usr/share/nushell/vendor/autoload/${_appname}-completions.nu"

	install -Dm644 "README-${pkgver}.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"

	install -Dm644 "LICENSE-${pkgver}" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
