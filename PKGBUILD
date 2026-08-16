# Maintainer: Robin Candau <antiz@archlinux.org>

pkgname=aps-bin
_pkgname="${pkgname%-bin}"
pkgver=1.3.7
pkgrel=1
pkgdesc="A fast and powerful patterns searcher for AUR packages sources (bin version)"
url="https://github.com/Antiz96/aps"
_raw_url="https://raw.githubusercontent.com/Antiz96/aps"
arch=('x86_64')
license=('GPL-3.0-or-later')
provides=("${_pkgname}")
conflicts=("${_pkgname}")
options=('!strip')
source=("README-${pkgver}.md::${_raw_url}/v${pkgver}/README.md")
source_x86_64=("${_pkgname}-${pkgver}-x86_64::${url}/releases/download/v${pkgver}/${_pkgname}-${pkgver}-x86_64")
sha256sums=('2d24dbd76361d212e251cd8cba6304cabf3743d407060cfef0f5da625b74d2f5')
sha256sums_x86_64=('a88384b37e2f19d4e21b29ec4212151490510113775a684d27110b0ff16988b4')

build() {
	chmod +x "${_pkgname}-${pkgver}-${CARCH}"
	"./${_pkgname}-${pkgver}-${CARCH}" completion bash > "${_pkgname}.bash"
	"./${_pkgname}-${pkgver}-${CARCH}" completion zsh > "${_pkgname}.zsh"
	"./${_pkgname}-${pkgver}-${CARCH}" completion fish > "${_pkgname}.fish"
	"./${_pkgname}-${pkgver}-${CARCH}" manual > "${_pkgname}.1"
}

package() {
	install -Dm 755 "${_pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/${_pkgname}"
	install -Dm 644 "${_pkgname}.bash" "${pkgdir}/usr/share/bash-completion/completions/${_pkgname}"
	install -Dm 644 "${_pkgname}.zsh" "${pkgdir}/usr/share/zsh/site-functions/_${_pkgname}"
	install -Dm 644 "${_pkgname}.fish" "${pkgdir}/usr/share/fish/vendor_completions.d/${_pkgname}.fish"
	install -Dm 644 "${_pkgname}.1" "${pkgdir}/usr/share/man/man1/${_pkgname}.1"
	install -Dm 644 "README-${pkgver}.md" "${pkgdir}/usr/share/doc/${_pkgname}/README.md"
}
