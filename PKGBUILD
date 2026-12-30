# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_pkgauthor=sheeki03
_pkgname=tirith
pkgname=${_pkgname}-bin
pkgdesc='Terminal security - catches homograph attacks, pipe-to-shell, ANSI injection'

pkgver=0.5.5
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
sha256sums=('9d282308d80abc0eec40f479e42a8ddb9accb796620d057fc7f6b33d1dce86ce'
            '0d96a4ff68ad6d4b6f1f30f713b18d5184912ba8dd389f86aa7710db079abcb0'
            '0fee41415c73ff61505504e6e651bf0ccba8165ad7f38763643c278529bb6025'
            '12f2ceacc469bb7993f8afedcab5c724bad5d6de13a7811f4ed68246fc738de2'
            '6f31c79d6c851ecbc05bfbcb542bb40a719942b4902238a1af89ef11815828a6'
            '90ec90a3a8a4e3651949b08c1082ad427ad6fd1da7591199367c0fb8e36b6916'
            '76b8e3efdd4654bfabd69dd7a911ed244dd0ea2654f121cb2aa77d704eaebde0'
            '79e203468284c10389535218e5b8eaadb3a2b0cb1fa77d699a952d75a013a8eb')
sha256sums_x86_64=('66c9f98c811465d8ff9a9cf589de4bb8a5e796230e66a13756fecb697a428c38')
sha256sums_aarch64=('e7bfb2312e4b8814b572987d188bfe175e4bd40ea6abd6b7a16e793c9b8ecb7a')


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
