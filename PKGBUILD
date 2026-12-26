# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_pkgauthor=sheeki03
_pkgname=tirith
pkgname=${_pkgname}-bin
pkgdesc='Terminal security - catches homograph attacks, pipe-to-shell, ANSI injection'

pkgver=0.5.3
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
sha256sums=('d0d12020e65683593d9b7137c5cd2509251ef5253276a07b49cb22a9122279df'
            '0d96a4ff68ad6d4b6f1f30f713b18d5184912ba8dd389f86aa7710db079abcb0'
            '0fee41415c73ff61505504e6e651bf0ccba8165ad7f38763643c278529bb6025'
            'fef79290d54121dfd782eae97e90c4bd060b91fe8b999b77f819aad310aa8dc4'
            'ec9c3b941482f71c71fcf2418975c2bb4be0c000b1dd4b4a8df280de18257395'
            '70dc323673c8a62f16baad49403aa2a1dedff2981bdf6dda2a67c657e197a6a4'
            '76b8e3efdd4654bfabd69dd7a911ed244dd0ea2654f121cb2aa77d704eaebde0'
            '79e203468284c10389535218e5b8eaadb3a2b0cb1fa77d699a952d75a013a8eb')
sha256sums_x86_64=('4780890465ab6231dab3954bd6b27362647909f2b3cadd66d851826d38a7c544')
sha256sums_aarch64=('d09132beea94d1d084a3e41353629f50c25068e8d522289ef14a05f61f717e8c')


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
