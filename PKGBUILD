# shellcheck disable=SC2034,SC2154,SC2164
# Old maintainer: Bogdan Burlacu <bogdan.burlacu@pm.me>
# Maintainer: Energetix/Dark Nebula <https://github.com/Jobanny-Friki>

pkgname="tsv-utils-bin"
_pkgname=tsv-utils
pkgver=2.2.0
pkgrel=2
pkgdesc="Command line tools for large, tabular data files. Filtering, statistics, \
sampling, joins and more. Self-contained official binary release package."
arch=('x86_64')
groups=('dlang')
url="https://github.com/eBay/tsv-utils"
license=('Boost')
provides=('tsv-utils')
conflicts=('tsv-utils')
source=(
	"${url}/releases/download/v${pkgver}/${_pkgname}-v${pkgver}_linux-x86_64_ldc2.tar.gz"
	"${_pkgname}-${pkgver}-src.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz"
)
sha256sums=(
	'f8b1132521ceaa566fee75f4b75a1e0a0ef654fc8f6212fb11d5ec65d427e412'
	'be0e64cf5e6da16023558b20d9cae970d1330c686be59114ae07e24b4e475efa'
)
_bin_files=(
	'csv2tsv' 'keep-header' 'number-lines' 'tsv-append' 'tsv-filter' 'tsv-join'
	'tsv-pretty' 'tsv-sample' 'tsv-select' 'tsv-summarize' 'tsv-uniq'
)

package() {
	cd "${srcdir}/${_pkgname}-v${pkgver}_linux-x86_64_ldc2"
	install -d "${pkgdir}/usr/bin"
	for file in "${_bin_files[@]}"; do
		install -m755 "bin/${file}" "${pkgdir}/usr/bin/${file}"
	done
	install -Dm644 LICENSE.txt "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE.txt"
	install -Dm644 bash_completion/tsv-utils "${pkgdir}/usr/share/bash-completion/completions/tsv-utils"
	cd "${srcdir}/${_pkgname}-${pkgver}"
	install -d "${pkgdir}/usr/share/doc/${pkgname}"
	cp -r --no-preserve=ownership docs "${pkgdir}/usr/share/doc/${pkgname}/"
	find "${pkgdir}/usr/share/doc/${pkgname}" -type d -exec chmod 755 {} +
	find "${pkgdir}/usr/share/doc/${pkgname}" -type f -exec chmod 644 {} +
	install -Dm644 README.md "${pkgdir}/usr/share/doc/${pkgname}/README.md"
}
