# Maintainer: Nix24 <nix24nya@gmail.com>

pkgname=maplemono-nf-cjk-unhinted
pkgver=8.1
pkgrel=1
pkgdesc="Maple Mono NF with Nerd Font icons and CJK (CN/TC/JP/KR) support (unhinted)"
arch=('any')
url="https://github.com/subframe7536/maple-font"
license=('OFL-1.1')
groups=('fonts')
conflicts=(
	'maplemono-nf-cn'
	'maplemono-nf-cn-unhinted'
	'maple-mono-nf-cn'
	'maple-mono-nf-cn-unhinted'
)

_locales=(CN TC JP KR)
_url="https://github.com/subframe7536/maple-font/releases/download/v${pkgver}"

source=(
	"MapleMono-NF-CN-unhinted-${pkgver}.zip::${_url}/MapleMono-NF-CN-unhinted.zip"
	"MapleMono-NF-TC-unhinted-${pkgver}.zip::${_url}/MapleMono-NF-TC-unhinted.zip"
	"MapleMono-NF-JP-unhinted-${pkgver}.zip::${_url}/MapleMono-NF-JP-unhinted.zip"
	"MapleMono-NF-KR-unhinted-${pkgver}.zip::${_url}/MapleMono-NF-KR-unhinted.zip"
)

sha256sums=(
	'48f84ca84e97db4da9205b855b6d56a641aa1993703ac71b78be3c5a832308c7'
	'f91ab7e9822792b2383f1891972126134bead2f27254127d5fc0947b9e0688e2'
	'5c1abff109045a1b3a498e8b9f795b22f9e1d035b02e883df26a81b130b44aee'
	'e6eb6918820ec3647adbe4b25db538490a8a045bf963992cadb7a0e17d2febbb'
)

noextract=(
	"MapleMono-NF-CN-unhinted-${pkgver}.zip"
	"MapleMono-NF-TC-unhinted-${pkgver}.zip"
	"MapleMono-NF-JP-unhinted-${pkgver}.zip"
	"MapleMono-NF-KR-unhinted-${pkgver}.zip"
)

package() {
	local _locale
	for _locale in "${_locales[@]}"; do
		bsdunzip "MapleMono-NF-${_locale}-unhinted-${pkgver}.zip" -d "MapleMono-NF-${_locale}-unhinted"
		install -d "$pkgdir/usr/share/fonts/MapleMono-NF-${_locale}-unhinted"
		install -Dm644 -t "$pkgdir/usr/share/fonts/MapleMono-NF-${_locale}-unhinted" "MapleMono-NF-${_locale}-unhinted"/*.ttf
	done
	install -d "$pkgdir/usr/share/licenses/${pkgname}"
	install -Dm644 -t "$pkgdir/usr/share/licenses/${pkgname}" "MapleMono-NF-CN-unhinted/LICENSE.txt"
}
