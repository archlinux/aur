# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_gitauthor=superradcompany
_gitname=microsandbox
_appname=${_gitname}
_execname=msb
pkgname=${_appname}-bin
pkgdesc="Easy, fast and local-first microVM runtime"

pkgver=0.8.7
pkgrel=1
_gitversion=v${pkgver}

arch=('x86_64' 'aarch64')
_barch=('linux-x86_64' 'linux-aarch64')

url="https://microsandbox.dev"
_ghurl="https://github.com/${_gitauthor}/${_gitname}"
_ghurlraw="https://raw.githubusercontent.com/${_gitauthor}/${_gitname}/${_gitversion}"

license=('Apache-2.0')

provides=("${_execname}")
conflicts=("${pkgname%-bin}")

makedepends=('sed')
depends=('glibc' 'libgcc')

options=('!strip')

source=("README-${pkgver}.md::${_ghurlraw}/README.md"
		"LICENSE-${pkgver}::${_ghurlraw}/LICENSE")
source_x86_64=("${_appname}-${arch[0]}-${pkgver}.tgz::${_ghurl}/releases/download/${_gitversion}/${_appname}-${_barch[0]}.tar.gz")
source_aarch64=("${_appname}-${arch[1]}-${pkgver}.tgz::${_ghurl}/releases/download/${_gitversion}/${_appname}-${_barch[1]}.tar.gz")
sha256sums=('5929836be695fde97c3172f4d88bd5d2ad9215d7fb9a366ce6a091981a54b90c'
            'a276ca3381fefb9cde42fccae847856085c76027557d62eee83f057eb6c53433')
sha256sums_x86_64=('7a7b6914f58bc0806585b128ce99b26088b2572a42be87531ef4424281b42572')
sha256sums_aarch64=('32df073f60645ba4be28b10beac30b47b6ea2d1511d42064efc9a49cdf7ead6d')


build() {
	cd "${srcdir}/" || exit

	mkdir -p "./completions"

	"./${_execname}" completion zsh > "./completions/${_execname}.zsh"
	"./${_execname}" completion bash > "./completions/${_execname}.bash"
	"./${_execname}" completion fish > "./completions/${_execname}.fish"
}

package() {
	cd "${srcdir}/" || exit

	_install_dir="/opt/${_appname}"

	install -Dm755 "${_execname}" -t "${pkgdir}/${_install_dir}/bin/"

	install -Dm755 libkrunfw.so.* -t "${pkgdir}/${_install_dir}/lib/"
	ldconfig -n "${pkgdir}/${_install_dir}/lib/"

	install -dm755 "${pkgdir}/usr/bin"
	ln -sf "${_install_dir}/bin/${_execname}" "${pkgdir}/usr/bin/${_execname}"

	install -Dm644 "completions/${_execname}.zsh" "${pkgdir}/usr/share/zsh/site-functions/_${_execname}"
	install -Dm644 "completions/${_execname}.bash" "${pkgdir}/usr/share/bash-completion/completions/${_execname}"
	install -Dm644 "completions/${_execname}.fish" "${pkgdir}/usr/share/fish/vendor_completions.d/${_execname}.fish"

	install -Dm644 "README-${pkgver}.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"

	install -Dm644 "LICENSE-${pkgver}" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
