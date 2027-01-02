# Maintainer: Nix24 <nix24nya@gmail.com>

pkgname=maplemono-nf-cjk
pkgver=8.1
pkgrel=1
pkgdesc="Maple Mono NF with Nerd Font icons and CJK (CN/TC/JP/KR) support (hinted)"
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
	"MapleMono-NF-CN-${pkgver}.zip::${_url}/MapleMono-NF-CN.zip"
	"MapleMono-NF-TC-${pkgver}.zip::${_url}/MapleMono-NF-TC.zip"
	"MapleMono-NF-JP-${pkgver}.zip::${_url}/MapleMono-NF-JP.zip"
	"MapleMono-NF-KR-${pkgver}.zip::${_url}/MapleMono-NF-KR.zip"
)

sha256sums=(
	'34a1cd03048c3a6f9e388e0ee34fdbb4c29fb466d33cf9864e90c71775ee3265'
	'aa634c60312825c7ed11a2741fa3997157ebaf77734010d36c66185f237ef1ac'
	'd81169b3a0582bc59a62aab99646ae0694587f9f8ba65aa7092f03bdcbd80e3f'
	'4a199a0965b15d60c2117292fcd7d5d2d54f49b6a9998b2842479ac53c627822'
)

noextract=(
	"MapleMono-NF-CN-${pkgver}.zip"
	"MapleMono-NF-TC-${pkgver}.zip"
	"MapleMono-NF-JP-${pkgver}.zip"
	"MapleMono-NF-KR-${pkgver}.zip"
)

package() {
	local _locale
	for _locale in "${_locales[@]}"; do
		bsdunzip "MapleMono-NF-${_locale}-${pkgver}.zip" -d "MapleMono-NF-${_locale}"
		install -d "$pkgdir/usr/share/fonts/MapleMono-NF-${_locale}"
		install -Dm644 -t "$pkgdir/usr/share/fonts/MapleMono-NF-${_locale}" "MapleMono-NF-${_locale}"/*.ttf
	done
	install -d "$pkgdir/usr/share/licenses/${pkgname}"
	install -Dm644 -t "$pkgdir/usr/share/licenses/${pkgname}" "MapleMono-NF-CN/LICENSE.txt"
}
