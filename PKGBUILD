# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_pkgauthor=sheeki03
_pkgname=tirith
pkgname=${_pkgname}-bin
pkgdesc='Terminal security - catches homograph attacks, pipe-to-shell, ANSI injection'

pkgver=0.5.1
pkgrel=1
_pkgvername=v${pkgver}

arch=('x86_64' 'aarch64')
_barch=('x86_64-unknown-linux-gnu' 'aarch64-unknown-linux-gnu')

url="https://github.com/${_pkgauthor}/${_pkgname}"
_urlraw="https://raw.githubusercontent.com/${_pkgauthor}/${_pkgname}/${_pkgvername}"

license=('AGPL-3.0-only')

provides=("${_pkgname}")
conflicts=("${_pkgname}")
depends=('glibc' 'libgcc' 'bash' 'zsh')

options=('!strip')

install="${_pkgname}.install"

source=("README-${pkgver}.md::${_urlraw}/README.md"
		"LICENSE-${pkgver}::${_urlraw}/LICENSE-AGPL"
		"${_pkgname}-${pkgver}.sh::${_urlraw}/crates/tirith/assets/shell/${_pkgname}.sh"
		"bash-${pkgver}.hook::${_urlraw}/crates/tirith/assets/shell/lib/bash-hook.bash"
		"zsh-${pkgver}.hook::${_urlraw}/crates/tirith/assets/shell/lib/zsh-hook.zsh"
		"fish-${pkgver}.hook::${_urlraw}/crates/tirith/assets/shell/lib/fish-hook.fish"
		"nushell-${pkgver}.hook::${_urlraw}/crates/tirith/assets/shell/lib/nushell-hook.nu"
		"powershell-${pkgver}.hook::${_urlraw}/crates/tirith/assets/shell/lib/powershell-hook.ps1")
source_x86_64=("${_pkgname}-${arch[0]}-${pkgver}.tgz::${url}/releases/download/${_pkgvername}/${_pkgname}-${_barch[0]}.tar.gz")
source_aarch64=("${_pkgname}-${arch[1]}-${pkgver}.tgz::${url}/releases/download/${_pkgvername}/${_pkgname}-${_barch[1]}.tar.gz")
sha256sums=('3dcebe700e6aca5a4c101ce5e349c81c172de87c527e04634e8b8e9d275c9361'
            '0d96a4ff68ad6d4b6f1f30f713b18d5184912ba8dd389f86aa7710db079abcb0'
            '0fee41415c73ff61505504e6e651bf0ccba8165ad7f38763643c278529bb6025'
            '068340f706a0cdd32f3d2612cd88f49fd969c2a809422d2aaaeff458b5449675'
            '888da47ee888293929692dda436049ca979d8ab977348d58b60188d3c276bc85'
            'f572b6f9e1c11b81dc2a09243e2404ed370aee363fe7b9c85c9eaa13024995f0'
            '76b8e3efdd4654bfabd69dd7a911ed244dd0ea2654f121cb2aa77d704eaebde0'
            '9ef39540051dfcbc6bd79ce55e1ebbd131b37ff4b70c46a2ee1f9cdc36fe68c9')
sha256sums_x86_64=('36c2a65786ede926d3e1f259c4c19adb49b55514aa9c897d295ffff3bffe9a4d')
sha256sums_aarch64=('ad9dc2e756bace009de2c66e888b022181ebb780956a08e693e5bce92fab8bc5')


package() {
	cd "${srcdir}/" || exit

	# Application
	install -Dm755 "${_pkgname}" "${pkgdir}/usr/bin/${_pkgname}"

	# Shell hooks
	install -Dm644 "${_pkgname}-${pkgver}.sh" "${pkgdir}/usr/share/${_pkgname}/shell/${_pkgname}.sh"
	install -Dm644 "bash-${pkgver}.hook" "${pkgdir}/usr/share/${_pkgname}/shell/lib/bash-hook.bash"
	install -Dm644 "zsh-${pkgver}.hook" "${pkgdir}/usr/share/${_pkgname}/shell/lib/zsh-hook.zsh"
	install -Dm644 "fish-${pkgver}.hook" "${pkgdir}/usr/share/${_pkgname}/shell/lib/fish-hook.fish"
	install -Dm644 "nushell-${pkgver}.hook" "${pkgdir}/usr/share/${_pkgname}/shell/lib/nushell-hook.nu"
	install -Dm644 "powershell-${pkgver}.hook" "${pkgdir}/usr/share/${_pkgname}/shell/lib/powershell-hook.ps1"

	# Completions
	install -Dm644 "completions/${_pkgname}.bash" "${pkgdir}/usr/share/bash-completion/completions/${_pkgname}"
	install -Dm644 "completions/_${_pkgname}" "${pkgdir}/usr/share/zsh/site-functions/_${_pkgname}"
	install -Dm644 "completions/${_pkgname}.fish" "${pkgdir}/usr/share/fish/vendor_completions.d/${_pkgname}.fish"

	# Man page
	install -Dm644 "man/${_pkgname}.1" "${pkgdir}/usr/share/man/man1/${_pkgname}.1"

	# Readme
	install -Dm644 "README-${pkgver}.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"

	# License
	install -Dm644 "LICENSE-${pkgver}" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
