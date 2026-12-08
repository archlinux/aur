# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>
# Contributor: Tommy Falkowski <tommy@byteowlz.com>

_gitauthor=byteowlz
_gitname=sx
_appname=${_gitname}
pkgname=${_appname}-bin
pkgdesc="Multi-engine web search from the command line"

pkgver=2.6.0
pkgrel=1
_gitversion=v${pkgver}

arch=('x86_64' 'aarch64')
_barch=('x86_64-unknown-linux-gnu' 'aarch64-unknown-linux-gnu')

_ghurl="https://github.com/${_gitauthor}/${_gitname}"
_ghurlraw="https://raw.githubusercontent.com/${_gitauthor}/${_gitname}/${_gitversion}"
url=${_ghurl}

license=('MIT')

provides=("${_appname}")
conflicts=("${_appname}")

options=(!strip)

source=("README-${pkgver}.md::${_ghurlraw}/README.md"
		"LICENSE-${pkgver}::${_ghurlraw}/LICENSE")
source_x86_64=("${_appname}-${arch[0]}-${pkgver}.tgz::${_ghurl}/releases/download/${_gitversion}/${_gitname}-${_gitversion}-${_barch[0]}.tar.gz")
source_aarch64=("${_appname}-${arch[1]}-${pkgver}.tgz::${_ghurl}/releases/download/${_gitversion}/${_gitname}-${_gitversion}-${_barch[1]}.tar.gz")
sha256sums=('e6b3f3b5f3313ad6be930aed3f625e03b63c692cd6facfb5d13ff09855d08916'
            '647221b987aeb9a07979d10ff7ca51dea253d3baca226aee75838f7f72b72bf1')
sha256sums_x86_64=('f7d879425cd09646f084c58e5a34c129477ffd56bce97aa1108ce733929a39e5')
sha256sums_aarch64=('5c334d50bbbedfc729490f456b14e2a7b7ad01cd3e69e1765958dc29790c2964')


case ${CARCH} in
  ${arch[0]})
    _CARCH=${_barch[0]}
    ;;

  ${arch[1]})
    _CARCH=${_barch[1]}
    ;;
esac

build() {
	cd "${srcdir}/${_gitname}-${_gitversion}-${_CARCH}/" || exit

    mkdir -p completions
    ./"bin/${_appname}" completion zsh > "completions/${_appname}.zsh"
    ./"bin/${_appname}" completion bash > "completions/${_appname}.bash"
    ./"bin/${_appname}" completion fish > "completions/${_appname}.fish"
}

package() {
	cd "${srcdir}/${_gitname}-${_gitversion}-${_CARCH}/" || exit

	install -Dm755 "bin/${_appname}" "${pkgdir}/usr/bin/${_appname}"

    install -Dm644 "completions/${_appname}.bash" "${pkgdir}/usr/share/bash-completion/completions/${_appname}"
    install -Dm644 "completions/${_appname}.zsh" "${pkgdir}/usr/share/zsh/site-functions/_${_appname}"
    install -Dm644 "completions/${_appname}.fish" "${pkgdir}/usr/share/fish/vendor_completions.d/${_appname}.fish"

	install -Dm644 "README.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"

	install -Dm644 "LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
