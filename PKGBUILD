# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_gitauthor=l1a
_gitname=retch
_appname=${_gitname}
pkgname=${_appname}-bin
pkgdesc="A fast, feature-rich system information fetcher written in Rust"

pkgver=0.38.1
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

depends=()

options=('!strip')

source=("MAN-${pkgver}.1::${_ghurl}/releases/download/${_gitversion}/${_appname}.1"
		"README-${pkgver}.md::${_ghurlraw}/README.md"
		"LICENSE-${pkgver}::${_ghurlraw}/LICENSE")
source_x86_64=("${_appname}-${arch[0]}-${pkgver}::${_ghurl}/releases/download/${_gitversion}/${_appname}-${_barch[0]}")
source_aarch64=("${_appname}-${arch[1]}-${pkgver}.tgz::${_ghurl}/releases/download/${_gitversion}/${_appname}-${_barch[1]}")
sha256sums=('59e123ff1f3458b9d96facfb1448cce46c3bac34a9b0bea10f04805516c178bf'
            'f351064c583bfabe8ea1991362ad7e6f4a3abcf5d1f04853ae71e12a49f810e7'
            '3972dc9744f6499f0f9b2dbf76696f2ae7ad8af9b23dde66d6af86c9dfb36986')
sha256sums_x86_64=('989e9034cf1f9e8f28c43205242681364592b4ec4ee4c9547787b962fa61d078')
sha256sums_aarch64=('76182d85f0fe25cac26ce1e730e45bd44e2431f245ee15bbf02c1ac7c00ab9e3')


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
