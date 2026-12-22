# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_gitauthor=l1a
_gitname=retch
_appname=${_gitname}
pkgname=${_appname}-bin
pkgdesc="A fast, feature-rich system information fetcher written in Rust"

pkgver=0.37.6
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
sha256sums=('c20a76fbf500a22105cb3b896688906ecfdccc258f93f8b05f8988c87b0d0207'
            '6105f0f79f12e26cda071a9d1ca13acde1f289b8c6896e51c482d9ea341581cb'
            '3972dc9744f6499f0f9b2dbf76696f2ae7ad8af9b23dde66d6af86c9dfb36986')
sha256sums_x86_64=('fb5b9fdd77bdfb52d266930babb3a76a0bc67434a2a5e4dd5582773518a9461e')
sha256sums_aarch64=('d090b8924023aaec953de377229673744707f92fa1a9ff7aaa35e95c589a184d')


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
