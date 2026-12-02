# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_gitauthor=nao1215
_gitname=social-terminal-clients
_appbase=${_gitname}
_appname=(bsky msky mstdn nstr)
pkgname=${_appbase}-bin
pkgdesc="Bluesky, Misskey, Mastodon and Nostr clients for the terminal, with pictures and videos inline"

pkgver=0.21.0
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
sha256sums=('2437b4803350f803245c0aa203cda09c4f12ed152b10460b207c9444f99b8ae9'
            'cb7d1814f32f7d2e9bbec13563f87ade19b92d6a43a62c6f69ccac359cc1bbd9'
            '192d385e901927e0e4f6c16540c61525f334a732020f010d04e462fae0f8104d')
sha256sums_x86_64=('cf9245d321f51571a0687e07d598d9272219a40f7403c245783d916fec4d6573'
                   '4d785491abeae11a7da04f42e86e0b37a4eaeaeb45121921c36cae7fbd71802c'
                   'c145a17eaa044bfd8d5f57ddb59967cc4ea93310e8c769008bf9a3818e5cb72c'
                   '78f71cbc29692b023738f40efbfe0c92120cec9a06dd2397e01db9991db2e5ed')
sha256sums_aarch64=('631bc0cff605eaf5c9bccdc60e466578394067e67f5298d062d3f32a12027f60'
                    '678ec3b0571f2cdeb0db33bb88490bcb5ece86f7564f55919f2ccc11635f2d05'
                    '5572d192f0b0c31b71186af410cedbdc43c3782194b236c096063baebd2235d7'
                    'd31fd2faa3ab0ca7b5010e440b7dddc3e13e519a8c476321b6a911c2a86be270')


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
