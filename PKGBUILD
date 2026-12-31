# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_gitauthor=joewalnes
_gitname=zepto
_appname=${_gitname}
pkgname=${_appname}-bin
pkgdesc="A modern, intuitive, terminal text editor. Single file. No dependencies. No config."

pkgver=2026.12.31
pkgrel=2
_gitversion=fc256b3

arch=('any')

_ghurl="https://github.com/${_gitauthor}/${_gitname}"
_ghurlraw="https://raw.githubusercontent.com/${_gitauthor}/${_gitname}/${_gitversion}"
url="https://zepto.now/"

license=('MIT')

depends=('perl')
provides=("${_appname}")
conflicts=("${_appname}")

source=("LICENSE-${pkgver}::${_ghurlraw}/LICENSE"
		"BUGS-${pkgver}.md::${_ghurlraw}/bugs.md"
		"ASKS-${pkgver}.md::${_ghurlraw}/ASKS.md"
		"README-${pkgver}.md::${_ghurlraw}/README.md"
		"CLAUDE-${pkgver}.md::${_ghurlraw}/CLAUDE.md"
		"DESIGN-${pkgver}.md::${_ghurlraw}/DESIGN.md"
		"LESSONS-${pkgver}.md::${_ghurlraw}/LESSONS.md"
		"FEATURES-${pkgver}.md::${_ghurlraw}/FEATURES.md"
		"SECURITY-${pkgver}.md::${_ghurlraw}/docs/SECURITY.md"
		"CODE_QUALITY-${pkgver}.md::${_ghurlraw}/docs/CODE_QUALITY.md"
		"UI_GUIDELINES-${pkgver}.md::${_ghurlraw}/docs/UI_GUIDELINES.md"
		"FIND_REPLACE_SPEC-${pkgver}.md::${_ghurlraw}/docs/FIND_REPLACE_SPEC.md"
		"ABOUT-${pkgver}.md::${_ghurlraw}/docs/help/about.md"
		"LICENSE-${pkgver}.md::${_ghurlraw}/docs/help/license.md"
		"TUTORIAL-${pkgver}.md::${_ghurlraw}/docs/help/tutorial.md"
		"CHANGELOG-${pkgver}.md::${_ghurlraw}/docs/help/changelog.md"
		"${_appname}-${pkgver}::${_ghurl}/releases/download/${_gitversion}/${_appname}")
sha256sums=('9f3273e5e01858ed10ab7a253cbd6b1abd7259bd9b4b3fd1dfafc3bf902e89c3'
            '4c165e360bbaf0acd4434be80962e5a1dbbfcfc1d49991321e355dfd08c63f78'
            'f1ae926476fdab620540cd2ac21172ffd4afd1ff089092604405dc5783364452'
            'adbdd372d21022f4eff4b8f132b006a3f4471d67034f903c74dfd0a51677a992'
            '34486d8f8c9cb5d3e0c406e0bda8d88930fe0d8cfc2c9e451737da46ace5bb59'
            'e5872e15f007ee9fbd7ee8a00b4d2ac57ff5e438d2f53189eb87103f63c0e8f0'
            'e579ffbb3112266a35e5d67d516d107d80381ed81a7408d71637a06df4a07cd2'
            '3ff4d07399319c54448d44dd518a9c27650ee67d6c5557dd4a8448eebe02413e'
            '286819d0c9035ce30cf4e49f35024ed252dfcd83b361b4b665fa3d24ff4d30ae'
            '1d672808d1c13dc6491af1ad548e4a2f8f4c763651eb1ad0c462f69c4a9d4612'
            '3868d83ddf5ec773b06bc20385eac7d3f95964d00bf9c75ee91f8be6f21d4538'
            'c615886c4e71268fd066bdb482e3c33bea2fcf88dff445a49368d1241aedde58'
            'c97ec2b234a78d83be6f13c97f3063edc0b7020e7c35887c0c04c847089e08dc'
            '84ea3ad12fa76e27f2e64add84a9b3fc50986c426b2b6fd65df3f582f3f20661'
            '83b65da09e4fbc0361f975b8a4a2e68d7d07f42475885e8f19f2431a6afc92fe'
            'dbd3221dd3b12ca35a1bd38994e6be8e3e053702470267ed35e72302c0bdb179'
            '53a821e42de264f269ceeef29d521baf9a915e47a3adc058228d0b1f511222eb')


prepare() {
	cd "${srcdir}/" || exit

	chmod +x "${_appname}-${pkgver}"
}

package() {
	cd "${srcdir}/" || exit

	install -Dm755 "${_appname}-${pkgver}" "${pkgdir}/usr/bin/${_appname}"

	install -Dm644 "FIND_REPLACE_SPEC-${pkgver}.md" "${pkgdir}/usr/share/doc/${pkgname}/FIND_REPLACE_SPEC.md"
	install -Dm644 "UI_GUIDELINES-${pkgver}.md" "${pkgdir}/usr/share/doc/${pkgname}/UI_GUIDELINES.md"
	install -Dm644 "CODE_QUALITY-${pkgver}.md" "${pkgdir}/usr/share/doc/${pkgname}/CODE_QUALITY.md"
	install -Dm644 "CHANGELOG-${pkgver}.md" "${pkgdir}/usr/share/doc/${pkgname}/CHANGELOG.md"
	install -Dm644 "TUTORIAL-${pkgver}.md" "${pkgdir}/usr/share/doc/${pkgname}/TUTORIAL.md"
	install -Dm644 "FEATURES-${pkgver}.md" "${pkgdir}/usr/share/doc/${pkgname}/FEATURES.md"
	install -Dm644 "SECURITY-${pkgver}.md" "${pkgdir}/usr/share/doc/${pkgname}/SECURITY.md"
	install -Dm644 "LESSONS-${pkgver}.md" "${pkgdir}/usr/share/doc/${pkgname}/LESSONS.md"
	install -Dm644 "LICENSE-${pkgver}.md" "${pkgdir}/usr/share/doc/${pkgname}/LICENSE.md"
	install -Dm644 "README-${pkgver}.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"
	install -Dm644 "DESIGN-${pkgver}.md" "${pkgdir}/usr/share/doc/${pkgname}/DESIGN.md"
	install -Dm644 "CLAUDE-${pkgver}.md" "${pkgdir}/usr/share/doc/${pkgname}/CLAUDE.md"
	install -Dm644 "ABOUT-${pkgver}.md" "${pkgdir}/usr/share/doc/${pkgname}/ABOUT.md"
	install -Dm644 "ASKS-${pkgver}.md" "${pkgdir}/usr/share/doc/${pkgname}/ASKS.md"
	install -Dm644 "BUGS-${pkgver}.md" "${pkgdir}/usr/share/doc/${pkgname}/BUGS.md"

	install -Dm644 "LICENSE-${pkgver}" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
