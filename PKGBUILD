# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_gitauthor=nao1215
_gitname=social-terminal-clients
_appbase=${_gitname}
_appname=(bsky msky mstdn nstr)
pkgname=${_appbase}-bin
pkgdesc="Bluesky, Misskey, Mastodon and Nostr clients for the terminal, with pictures and videos inline"

pkgver=0.21.1
pkgrel=1
_gitversion=v${pkgver}

arch=('x86_64' 'aarch64')
_barch=('x86_64-unknown-linux-gnu' 'aarch64-unknown-linux-gnu')

_ghurl="https://github.com/${_gitauthor}/${_gitname}"
_ghurlraw="https://raw.githubusercontent.com/${_gitauthor}/${_gitname}/${_gitversion}"
url=${_ghurl}

license=('MIT')

provides=("${_appname[@]}")
conflicts=("${pkgname%-bin}")

options=('!strip')

source=("${_appbase}-${pkgver}-checksums.txt::${_ghurl}/releases/download/${_gitversion}/checksums.txt"
		"README-${pkgver}.md::${_ghurlraw}/README.md"
		"LICENSE-${pkgver}::${_ghurlraw}/LICENSE")
source_x86_64=("${_appname[0]}-${pkgver}-${arch[0]}.tgz::${_ghurl}/releases/download/${_gitversion}/${_appname[0]}-${_gitversion}-${_barch[0]}.tar.gz"
			   "${_appname[1]}-${pkgver}-${arch[0]}.tgz::${_ghurl}/releases/download/${_gitversion}/${_appname[1]}-${_gitversion}-${_barch[0]}.tar.gz"
			   "${_appname[2]}-${pkgver}-${arch[0]}.tgz::${_ghurl}/releases/download/${_gitversion}/${_appname[2]}-${_gitversion}-${_barch[0]}.tar.gz"
			   "${_appname[3]}-${pkgver}-${arch[0]}.tgz::${_ghurl}/releases/download/${_gitversion}/${_appname[3]}-${_gitversion}-${_barch[0]}.tar.gz")
source_aarch64=("${_appname[0]}-${pkgver}-${arch[1]}.tgz::${_ghurl}/releases/download/${_gitversion}/${_appname[0]}-${_gitversion}-${_barch[1]}.tar.gz"
				"${_appname[1]}-${pkgver}-${arch[1]}.tgz::${_ghurl}/releases/download/${_gitversion}/${_appname[1]}-${_gitversion}-${_barch[1]}.tar.gz"
				"${_appname[2]}-${pkgver}-${arch[1]}.tgz::${_ghurl}/releases/download/${_gitversion}/${_appname[2]}-${_gitversion}-${_barch[1]}.tar.gz"
				"${_appname[3]}-${pkgver}-${arch[1]}.tgz::${_ghurl}/releases/download/${_gitversion}/${_appname[3]}-${_gitversion}-${_barch[1]}.tar.gz")
sha256sums=('a9c6527c01c47fafa077a1c59d0aecf8aba026158e066098fc68b699799a4dfb'
            '0d8c15ea67e50b60de06f5c2db42bf53b56a8e2c6f721a247d8baa30219e0410'
            '192d385e901927e0e4f6c16540c61525f334a732020f010d04e462fae0f8104d')
sha256sums_x86_64=('aebf90e906fb2b32f27bf65faa564082fdc36f8aa1205eda664fa16edb1bb6f0'
                   '16453007dbb91cd29fe31c8b4ca0a026b6e4d1702c306e38201766e2eedf028c'
                   'b369f4c74fb1e3422c9abe86fdefda66886de1b04d5246989e145330c64a8e1a'
                   'e1189abfd3d8633ef45f77ba733615aeb2182f46a23627c2d783e4b4c7a466e2')
sha256sums_aarch64=('e38262bf18c9fa75bb0b68cb97cb2905145d7d8a9790f0549fcbd003dbd1c3cc'
                    '9c204bbc711ff38b6fc66a9c2fe1a53d81616f62cf619fa986bda6145ebf2ebf'
                    'cb41e37289527cb59eb112ea461178646a805ef237da7234eae672b804c1788d'
                    'e2396d794db46b5f5476ee52cddd0f7ef37c7a3a8371350e9e39b8e40733a9a7')


verify() {
	cp "${_appbase}-${pkgver}-checksums.txt" "checksums.txt"
	sed -n \
		-e "/${_appname[0]}-${_gitversion}-${_barch[0]}.tar.gz/{s//${_appname[0]}-${pkgver}-${arch[0]}.tgz/g;p;}" \
		-e "/${_appname[1]}-${_gitversion}-${_barch[0]}.tar.gz/{s//${_appname[1]}-${pkgver}-${arch[0]}.tgz/g;p;}" \
		-e "/${_appname[2]}-${_gitversion}-${_barch[0]}.tar.gz/{s//${_appname[2]}-${pkgver}-${arch[0]}.tgz/g;p;}" \
		-e "/${_appname[3]}-${_gitversion}-${_barch[0]}.tar.gz/{s//${_appname[3]}-${pkgver}-${arch[0]}.tgz/g;p;}" \
		-e "/${_appname[0]}-${_gitversion}-${_barch[1]}.tar.gz/{s//${_appname[0]}-${pkgver}-${arch[1]}.tgz/g;p;}" \
		-e "/${_appname[1]}-${_gitversion}-${_barch[1]}.tar.gz/{s//${_appname[1]}-${pkgver}-${arch[1]}.tgz/g;p;}" \
		-e "/${_appname[2]}-${_gitversion}-${_barch[1]}.tar.gz/{s//${_appname[2]}-${pkgver}-${arch[1]}.tgz/g;p;}" \
		-e "/${_appname[3]}-${_gitversion}-${_barch[1]}.tar.gz/{s//${_appname[3]}-${pkgver}-${arch[1]}.tgz/g;p;}" \
		-i "checksums.txt"

	sha256sum -c --ignore-missing "checksums.txt"
}

package() {
	cd "${srcdir}/" || exit

	for app in ${_appname[@]}; do
		install -Dm755 "${app}" "${pkgdir}/usr/bin/${app}"
	done

	install -Dm644 "README-${pkgver}.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"

	install -Dm644 "LICENSE-${pkgver}" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
