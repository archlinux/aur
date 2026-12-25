# Maintainer: Scott <158021536+nathawatc@users.noreply.github.com>
# Contributor: Mohamed tarek <Mokhamed_tarek@mail.ru>
# Contributor: rotzelbart <tausendkubik@gmail.com>
# Contributor: TechVio <68242352+techvio1@users.noreply.github.com>
# Contributor: chn <g897331845@gmail.com>
# Contributor: Hunter Wittenborn <git@hunterwittenborn.me>
# Contributor: Alfin Bakhtiar Ilhami <alfin at nuclea dot id>
# Contributor: Jan-Tarek Butt <tarek at ring0 dot de>
# shellcheck shell=bash disable=SC2034,SC2154,SC2164

pkgname=bootstrap-studio
pkgver=9.0.3
pkgrel=1
pkgdesc="A powerful desktop application that helps you design and publish beautiful websites"
arch=("x86_64")
license=('LicenseRef-custom')
url="https://bootstrapstudio.io/"
depends=(
	'alsa-lib'
	'gtk3'
	'libcups'
	'nss'
)
optdepends=(
	'xdg-utils: Open URLs and browser previews'
)
options=('!strip')

source=("${pkgname}-${pkgver}.AppImage::https://releases.bootstrapstudio.io/${pkgver}/Bootstrap%20Studio.AppImage")
b2sums=('70341e5dfca6cac94e5778b36c2abaeb6933092551a7e2e7e423f4d91eb07d08c6368e9d3d79161f7b5ba622834659ac8d30afdd91b86a2cb2b2e23218267329')

prepare() {
	rm -rf -- "${srcdir:?}/squashfs-root"
	chmod +x "${pkgname}-${pkgver}.AppImage"
	./"${pkgname}-${pkgver}.AppImage" --appimage-extract > /dev/null
	sed -i 's|^Exec=.*|Exec=bootstrap-studio %U|' squashfs-root/bstudio.desktop
}

package() {
	# Application files
	install -d "${pkgdir}/opt/${pkgname}"
	cp -R "${srcdir}/squashfs-root" "${pkgdir}/opt/${pkgname}"

	# Launcher
	install -d "${pkgdir}/usr/bin"
	ln -s "../../opt/${pkgname}/squashfs-root/AppRun" "${pkgdir}/usr/bin/${pkgname}"

	# Desktop entry & icons
	install -Dm644 "${srcdir}/squashfs-root/bstudio.desktop" \
		"${pkgdir}/usr/share/applications/bstudio.desktop"
	cp -R "${srcdir}/squashfs-root/usr/share/icons" "${pkgdir}/usr/share/"

	# Licenses
	install -d "${pkgdir}/usr/share/licenses/${pkgname}"
	ln -sr "${pkgdir}/opt/${pkgname}/squashfs-root/"{LICENSE.electron.txt,LICENSES.chromium.html} \
		"${pkgdir}/usr/share/licenses/${pkgname}/"
}
