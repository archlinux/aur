# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>
# Maintainer: tee < teeaur at duck dot com >

_gitauthor=Michael-A-Kuykendall
_gitname=shimmy
_appname=${_gitname}
pkgname=${_appname}-bin
pkgdesc="Drop-in OpenAI API Replacement for Local LLMs"

pkgver=2.7.0
pkgrel=1
_gitversion=v${pkgver}

arch=('x86_64') # 'aarch64')
_barch=('linux-x86_64' 'linux-aarch64')

_ghurl="https://github.com/${_gitauthor}/${_gitname}"
_ghurlraw="https://raw.githubusercontent.com/${_gitauthor}/${_gitname}/${_gitversion}"
url=${_ghurl}

license=('MIT')

provides=("${_appname}")
conflicts=("${_appname}")
depends=('glibc' 'libgcc')

options=(!strip)

source=("README-${pkgver}.md::${_ghurlraw}/README.md"
		"README-DOCKER-${pkgver}.md::${_ghurlraw}/README-DOCKER.md"
		"CONTRIBUTING-${pkgver}.md::${_ghurlraw}/CONTRIBUTING.md"
		"DEVELOPERS-${pkgver}.md::${_ghurlraw}/DEVELOPERS.md"
		"ROADMAP-${pkgver}.md::${_ghurlraw}/ROADMAP.md"
		"DCO-${pkgver}.md::${_ghurlraw}/DCO.md"
		"SECURITY-${pkgver}.md::${_ghurlraw}/SECURITY.md"
		"SPONSORS-${pkgver}.md::${_ghurlraw}/SPONSORS.md"
		"CHANGELOG-${pkgver}.md::${_ghurlraw}/CHANGELOG.md"
		"CODE_OF_CONDUCT-${pkgver}.md::${_ghurlraw}/CODE_OF_CONDUCT.md"
		"RELEASE_PROCESS-${pkgver}.md::${_ghurlraw}/RELEASE_PROCESS.md"
		"RELEASE_GATES_CHECKLIST-${pkgver}.md::${_ghurlraw}/RELEASE_GATES_CHECKLIST.md"
		"LICENSE-${pkgver}::${_ghurlraw}/LICENSE")
source_x86_64=("${_appname}-${arch[0]}-${pkgver}::${_ghurl}/releases/download/${_gitversion}/${_gitname}-${_barch[0]}")
#source_aarch64=("${_appname}-${arch[1]}-${pkgver}::${_ghurl}/releases/download/${_gitversion}/${_gitname}-${_barch[1]}")
sha256sums=('ad5cbb34118f6e7a92858a7169ecd388f216d024f02c3fcca03c5db0abcfd3a2'
            '93bc3b8cab6b165acf06d3a438e7161627daa3575cc55ee237a736c310b83682'
            '5f45f7afc8556322771be18b626645d3f382d0ca75083b0989f7dc83ec39d7fd'
            '7ae6fa9230d7dab640a9a52af2a373b950fbe21aafa95cfdc9485a14b8530130'
            '9990fa1f568c3468757e25b8ef487091bf9589d9fc3367cddb306f55957bf594'
            '73aa9be73473a812e75fc54051331076822098405ffd239254162db513c7af54'
            '968370205c18aebba2ff0be8abd2d7d9e0b1ce5877310624c5653e0a2b0c80fe'
            '6a98e046adc06e8979bc67a3b4aaedbd43a81c0babc4a90c286acf172c78abcb'
            '78af9de532246dc7a5f53e1d98ec4369211b98dd6a600258852b1585775a6df9'
            'e17b82ab91ef9646b2aa2d0ea4b800a949a9e7cc94273c6e03ebe82bb3f8ffd1'
            'a6aa6a09147f8962d0d070c68c777781afddd230f80166c666c586c80ce2f34d'
            'f1dec7fadcbaa82c9981d9459de6f02054bf93cd767dfc8b9e224822e7dcff00'
            '13407a4bf45d95fb4c3db4e62d85e0d400a0891113172942ae436ed9b3e9ae85')
sha256sums_x86_64=('2d9d77290b69e742892aa6ea036874731478cf5345b432a1c5d02add9939534f')
#sha256sums_aarch64=('107a5a394367a1661e6b6e7a059ff0ad9f4145e707a02cf0572fea5de803582d')


package() {

	install -Dm755 "${_appname}-${CARCH}-${pkgver}" "${pkgdir}/usr/bin/${_appname}"

	install -Dm644 "README-${pkgver}.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"
	install -Dm644 "README-DOCKER-${pkgver}.md" "${pkgdir}/usr/share/doc/${pkgname}/README-DOCKER.md"
	install -Dm644 "CONTRIBUTING-${pkgver}.md" "${pkgdir}/usr/share/doc/${pkgname}/CONTRIBUTING.md"
	install -Dm644 "DEVELOPERS-${pkgver}.md" "${pkgdir}/usr/share/doc/${pkgname}/DEVELOPERS.md"
	install -Dm644 "ROADMAP-${pkgver}.md" "${pkgdir}/usr/share/doc/${pkgname}/ROADMAP.md"
	install -Dm644 "DCO-${pkgver}.md" "${pkgdir}/usr/share/doc/${pkgname}/DCO.md"
	install -Dm644 "SECURITY-${pkgver}.md" "${pkgdir}/usr/share/doc/${pkgname}/SECURITY.md"
	install -Dm644 "SPONSORS-${pkgver}.md" "${pkgdir}/usr/share/doc/${pkgname}/SPONSORS.md"
	install -Dm644 "CHANGELOG-${pkgver}.md" "${pkgdir}/usr/share/doc/${pkgname}/CHANGELOG.md"
	install -Dm644 "CODE_OF_CONDUCT-${pkgver}.md" "${pkgdir}/usr/share/doc/${pkgname}/CODE_OF_CONDUCT.md"
	install -Dm644 "RELEASE_PROCESS-${pkgver}.md" "${pkgdir}/usr/share/doc/${pkgname}/RELEASE_PROCESS.md"
	install -Dm644 "RELEASE_GATES_CHECKLIST-${pkgver}.md" "${pkgdir}/usr/share/doc/${pkgname}/RELEASE_GATES_CHECKLIST.md"

	install -Dm644 "LICENSE-${pkgver}" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
