# Maintainer: Dan Griffiths <me at evertiro dot com>
# Maintainer: DiM

pkgname=astra-atlas-bin
_pkgname=astra-atlas
pkgver=3.4.2
pkgrel=1
pkgdesc='Fast, lightweight Material Design 3 file manager (prebuilt binary)'
arch=('x86_64')
url='https://github.com/AstraSuite/Atlas'
license=('GPL-3.0-only')
depends=(
	'libgcc'
	'libstdc++'
	'glibc'
	'kbookmarks'
	'kcoreaddons'
	'kfilemetadata'
	'kio'
	'kservice'
	'qt6-base'
	'qt6-declarative'
	'qt6-multimedia'
	'qt6-svg'
	'solid'
)
optdepends=(
	'qt6-webengine: viewing PDFs inside Atlas (QtPdf)'
	'qmltermwidget: the terminal panel under the files'
	'caelestia-cli: dynamic color scheme syncing with Caelestia'
	'exiv2: editing the EXIF comment of a photo'
	'ffmpeg: integrated video and audio manipulation'
	'kio-extras: sftp, smb and other network locations, MTP phones, and browsing archives inside Atlas'
	'git: inline repository status and branch tracking'
	'imagemagick: integrated image conversion and manipulation'
	'papirus-folders: optional live folder colours when Papirus is the icon theme'
	'papirus-icon-theme: optional, for live folder colours'
	'udisks2: mounting and ejecting external drives'
	'xdg-desktop-portal: desktop portal integration'
	'xdg-utils: default application launching'
	'bzip2: archive extraction and compression'
	'gzip: archive extraction and compression'
	'p7zip: archive extraction and compression'
	'tar: archive extraction and compression'
	'unzip: archive extraction and compression'
	'xz: archive extraction and compression'
	'zip: archive extraction and compression'
)
provides=('astra-atlas')
conflicts=('astra-atlas' 'astra-atlas-git')
options=('!strip' '!debug')
_raw="https://raw.githubusercontent.com/AstraSuite/Atlas/v${pkgver}"
source=(
	"${_pkgname}-v${pkgver}::https://github.com/AstraSuite/Atlas/releases/download/v${pkgver}/${_pkgname}-v${pkgver}"
	"atlas-${pkgver}.desktop::${_raw}/assets/atlas.desktop"
	"atlas-picker-${pkgver}.desktop::${_raw}/assets/atlas-picker.desktop"
	"atlas-${pkgver}.svg::${_raw}/assets/atlas.svg"
	"LICENSE-${pkgver}::${_raw}/LICENSE"
)
sha256sums=('ec5ecfb74370b8e72cac5206aaf91ba573b2a46ba9bf468a66fbe550e0c135be'
            '49435787e8a7f10352282942a390bbc9ed8f66145cae97d596a9ccec285cc1e3'
            'd4c254ae6e81f2c6af53feb772625f36244fba5585b7fa2083050c5911443c68'
            'f3fd75df97a5d8d5b971161c0300e894e15fbfac86097c88489781f34199bee5'
            '3972dc9744f6499f0f9b2dbf76696f2ae7ad8af9b23dde66d6af86c9dfb36986')

package() {
	install -Dm755 "${_pkgname}-v${pkgver}" "${pkgdir}/usr/bin/atlas"
	install -Dm644 "atlas-${pkgver}.desktop" "${pkgdir}/usr/share/applications/atlas.desktop"
	install -Dm644 "atlas-picker-${pkgver}.desktop" "${pkgdir}/usr/share/applications/atlas-picker.desktop"
	install -Dm644 "atlas-${pkgver}.svg" "${pkgdir}/usr/share/icons/hicolor/scalable/apps/atlas.svg"
	install -Dm644 "atlas-${pkgver}.svg" "${pkgdir}/usr/share/pixmaps/atlas.svg"
	install -Dm644 "LICENSE-${pkgver}" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
