# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_gitauthor=nao1215
_gitname=social-terminal-clients
_appbase=${_gitname}
_appname=(bsky msky mstdn nstr)
pkgname=${_appbase}-bin
pkgdesc="Bluesky, Misskey, Mastodon and Nostr clients for the terminal, with pictures and videos inline"

pkgver=0.20.0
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
sha256sums=('0663e2ec0bbfd2d85fd0548aba6e3556bf3e027a5723d94460307e37b893f153'
            'cb7d1814f32f7d2e9bbec13563f87ade19b92d6a43a62c6f69ccac359cc1bbd9'
            '192d385e901927e0e4f6c16540c61525f334a732020f010d04e462fae0f8104d')
sha256sums_x86_64=('52ac92f54ca0cb148700eb42a0a93c1f8904f47ef12ef304e3e3b6dcc5606c04'
                   'c4b50050584b9a74064971ef80959d4c76be547061e0ff0947b9b9a2d7367291'
                   '00bab955843f88b716d8ce19b3e2ebe8cf4772d7952e0445ca97deeaac68e010'
                   'be66929e2963b1c373337b63a60357d2c933660ccebabd26704816e092dbad55')
sha256sums_aarch64=('f273c353c020a6ff5f5fbca4ba4dfd127ae81f2c52c8c6674c4f47dd2b364316'
                    'b4404ba78fd3c73d9feab65b036357bf214296e946878cfe6d8cbbcd1bfeb900'
                    'bee4c16270a137d63d88553a64a791ff357aa625672a01c3bd3c34621c798531'
                    '31ef8427d09be7c5946347988119441bd4a184747dedcbee15c81c12b2cd99fe')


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
