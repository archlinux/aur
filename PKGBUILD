# Maintainer: Dan Griffiths <me at evertiro dot com>
# Maintainer: DiM

pkgname=astra-atlas-git
_pkgname=Atlas
pkgver=3.4.1.r0.gbf64158
pkgrel=1
pkgdesc='Fast, lightweight Material Design 3 file manager (git version)'
arch=('x86_64' 'aarch64')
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
makedepends=('cmake' 'git' 'qt6-shadertools')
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
conflicts=('astra-atlas' 'astra-atlas-bin')
options=('!lto')
source=("${_pkgname}::git+${url}.git")
sha256sums=('SKIP')

pkgver() {
	cd "${_pkgname}"
	git describe --long --tags --abbrev=7 | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

build() {
	cmake -B build -S "${_pkgname}" \
		-DCMAKE_BUILD_TYPE=None \
		-DCMAKE_INSTALL_PREFIX=/usr \
		-Wno-dev
	cmake --build build
}

package() {
	DESTDIR="${pkgdir}" cmake --install build
	install -Dm644 "${_pkgname}"/LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
	install -Dm644 "${_pkgname}"/THIRD_PARTY_NOTICES.md "${pkgdir}/usr/share/licenses/${pkgname}/THIRD_PARTY_NOTICES.md"
}
