# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_gitauthor=nao1215
_gitname=social-terminal-clients
_appbase=${_gitname}
_appname=(bsky msky mstdn nstr)
pkgname=${_appbase}-bin
pkgdesc="Bluesky, Misskey, Mastodon and Nostr clients for the terminal, with pictures and videos inline"

pkgver=0.20.1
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
sha256sums=('225da5b2c6c3cccbb2c785518a5d051a09fdc6afddb25a1263dda830f96618b7'
            'cb7d1814f32f7d2e9bbec13563f87ade19b92d6a43a62c6f69ccac359cc1bbd9'
            '192d385e901927e0e4f6c16540c61525f334a732020f010d04e462fae0f8104d')
sha256sums_x86_64=('1f1a97cd8612822ca95029bcdae183d9aef1bcdcf99b16bf8eb616b76deb0b4a'
                   '35ff0fb42b66361bb664b3aeb655520a400ae7155fa453586455e5c2cc8844f2'
                   '747c9aa4d700282687feac0ed975987d2f5ade0ee356fe09e5c14a770dc30d40'
                   '8e454b2051906c9d0398038126be1b2092e40fc84d847bfc6f2fe64b2d095183')
sha256sums_aarch64=('b0588bbe1d33739c8a33074c2c1358467d7ce5c751f0f4e0bf2ae4a6d24df89f'
                    '25884817c40fb8f72ff7c48c46efaf6e20b933b098c29f3b75c9859f9486ffbd'
                    '3bf9d2342a406b482eb301ae0efaf571a73554ffdf726e7c8f8fa8c7621626a8'
                    '54e05320eb903ec26e4fd51cc4d80057ae7e9b97343a19992b13f69e6add1746')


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
