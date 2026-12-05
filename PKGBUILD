# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_gitauthor=rotkonetworks
_gitname=zish
_appname=${_gitname}
pkgname=${_appname}-bin
pkgdesc="A fast shell interpreter, written in zig, with built-in AI agent and GGUF inference"

pkgver=0.26.2
pkgrel=1
_gitversion=v${pkgver}

arch=('x86_64' 'aarch64')
_barch=('x86_64-linux' 'aarch64-linux')

_ghurl="https://github.com/${_gitauthor}/${_gitname}"
_ghurlraw="https://raw.githubusercontent.com/${_gitauthor}/${_gitname}/${_gitversion}"
url=${_ghurl}

license=('MIT')

provides=("${_appname}")
conflicts=("${pkgname%-bin}")

makedepends=('jq' 'curl')
depends=('glibc')

options=('!strip')

source=("INDEX-${pkgver}.jsonl::${_ghurl}/releases/download/${_gitversion}/index.jsonl"
		"MANPAGE-${pkgver}.1::${_ghurlraw}/${_appname}.1"
		"README-${pkgver}.md::${_ghurlraw}/README.md"
		"LICENSE-${pkgver}::${_ghurlraw}/LICENSE")
source_x86_64=("${_appname}-${arch[0]}-${pkgver}::${_ghurl}/releases/download/${_gitversion}/${_appname}-${_barch[0]}")
source_aarch64=("${_appname}-${arch[1]}-${pkgver}::${_ghurl}/releases/download/${_gitversion}/${_appname}-${_barch[1]}")
sha256sums=('c3a857808017f9e1d1b44e7ad0709a8a306a8f58becc5339bae436f7264a691a'
            '025ff6a7fed7a7e2781481c504e497a66cb7c23e9b97b6575ea01451953bf9d6'
            '1e5b38c9cfcdab8aaa631f93d297aff283f7487a4e35815065a381d3b5e4b5e4'
            '1fb9fa70ab9186cceadfedf00366d587479450d9b8eae962c8719112ddad958c')
sha256sums_x86_64=('85222e34c6b872882bdc06d1136997893b02860bcebedd690e94b821e8be7238')
sha256sums_aarch64=('29759c6cc1c4324251e7d1835541cd72c78111cb3eb27a81a25a7a14b6f6b800')


prepare() {
	cd "${srcdir}/" || exit

	TARGET_TIER="standard"

	mkdir -p "feats/${TARGET_TIER}/"

	while read -r url; do
		echo "Downloading: ${url}"
		curl -sSL -O --output-dir "feats/${TARGET_TIER}/" "${url}"
	done < <(jq -r --arg a "${CARCH}" --arg t "${TARGET_TIER}" 'select(.arch == $a and .tier == $t) | .url' "./INDEX-${pkgver}.jsonl")
}

package() {
	cd "${srcdir}/" || exit

	TARGET_TIER="standard"

	install -Dm755 "${_appname}-${CARCH}-${pkgver}" "${pkgdir}/usr/bin/${_appname}"

	for archive in feats/${TARGET_TIER}/*.tar.gz; do
		[ -f "${archive}" ] || continue

		feature=$(basename "${archive}" | cut -d'-' -f1)

		install -d "${pkgdir}/usr/share/zish/feats/${TARGET_TIER}/${feature}"

		echo "Installing: ${feature}"
		tar -xf "${archive}" --no-same-owner -C "${pkgdir}/usr/share/zish/feats/${TARGET_TIER}/${feature}/"
	done

	install -Dm644 "MANPAGE-${pkgver}.1" "${pkgdir}/usr/share/man/man1/${_appname}.1"

	install -Dm644 "README-${pkgver}.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"

	install -Dm644 "LICENSE-${pkgver}" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
