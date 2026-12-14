# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>
# Maintainer: tee < teeaur at duck dot com >

_gitauthor=Michael-A-Kuykendall
_gitname=shimmy
_appname=${_gitname}
pkgname=${_appname}-bin
pkgdesc="Drop-in OpenAI API Replacement for Local LLMs"

pkgver=2.6.7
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
sha256sums=('b5763e264156819a593ca9f2586f7a022bdfcaf691c647fcc61bcdcfcb65f7d7'
            'd206f1adb23d2c74d4e765c983506d1d59c0c848a7368ba2e9595532d83dfd21'
            '5f45f7afc8556322771be18b626645d3f382d0ca75083b0989f7dc83ec39d7fd'
            'f69732721b3cad62fa607f532acf9ab4bdf7e2239b5c4046f196db1792cad6e7'
            '8f39a0b972fa6c2d1308277d54b2faf5e4a7aaff5fe8a9920f71af4208abe311'
            '73aa9be73473a812e75fc54051331076822098405ffd239254162db513c7af54'
            '775b626349def4d58678648cf8ba8f25f0f352f7e9a42512c8aab51ab9b3d7c4'
            '6a98e046adc06e8979bc67a3b4aaedbd43a81c0babc4a90c286acf172c78abcb'
            'cf718c1286d546c6a131f029fd081adb305cae27e49a844efbc955dd1d98481b'
            'e17b82ab91ef9646b2aa2d0ea4b800a949a9e7cc94273c6e03ebe82bb3f8ffd1'
            '6aaee8689ba6646ab160cbf983e5c55efd2dd895ff2fd7220d8dfede8b1798ec'
            '78b421cc245814033c42cdd8e95f36ee26410885b91a5482d294950c1f70a0aa'
            '13407a4bf45d95fb4c3db4e62d85e0d400a0891113172942ae436ed9b3e9ae85')
sha256sums_x86_64=('e61fc645e2ef8bcc61b69249b254124bb728bf70f0673908191557a97d5337d9')
#sha256sums_aarch64=('107a5a394367a1661e6b6e7a059ff0ad9f4145e707a02cf0572fea5de803582d')


package() {
	cd "${srcdir}/" || exit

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
