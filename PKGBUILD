# Maintainer: Rafael Baboni Dominiquini <rafaeldominiquini at gmail dot com>

_pkgname=celestia
pkgname=${_pkgname}-bin
pkgver=1.7.0
pkgrel=53
pkgdesc="Real-time space simulation"
arch=('x86_64')
url="https://celestiaproject.space/"
license=('GPL-2.0')

conflicts=("${_pkgname}")
provides=("${_pkgname}" 'libcspice.so')

depends=('glibc' 'libstdc++' 'libepoxy' 'libavif' 'luajit' 'libjpeg-turbo' 'libpng' 'ffmpeg' 'icu' 'fmt' 'freetype2' 'qt6-base' 'meshoptimizer' 'gltfpack')

_download_url="https://download.opensuse.org/repositories/home:/munix9:/celestia:/1.7/Arch/x86_64/"
_archive_extension="pkg.tar.zst"
_celestia_ui="qt6"

_version_cspice="67-9.1"
_version_celestia_app="git20261230+6e17cd9-1.1"
_version_celestia_data="git20261223+b361bb6-1.1"

source=(
	"$_download_url/celestia-data-${pkgver}~${_version_celestia_data}-any.${_archive_extension}"
	"$_download_url/celestia-textures-hires-${pkgver}~${_version_celestia_data}-any.${_archive_extension}"
	"$_download_url/celestia-textures-lores-${pkgver}~${_version_celestia_data}-any.${_archive_extension}"
	"$_download_url/celestia-textures-medres-${pkgver}~${_version_celestia_data}-any.${_archive_extension}"
)
source_x86_64=(
	"$_download_url/celestia-${pkgver}~${_version_celestia_app}-${arch[0]}.${_archive_extension}"
	"$_download_url/libcelestia-${pkgver}~${_version_celestia_app}-${arch[0]}.${_archive_extension}"
	"$_download_url/celestia-${_celestia_ui}-${pkgver}~${_version_celestia_app}-${arch[0]}.${_archive_extension}"

	"$_download_url/cspice-${_version_cspice}-${arch[0]}.${_archive_extension}"
)
sha256sums=('317113f9b43efa24eb786fcdc1ac739784af49b3cbcf3fb13418c9802482bef1'
            '98e0090de32982ec576774f16fb169e9a6f56f94c93c0a1ce0489eb0b4f98d05'
            '78044faa44c418aa2c6be09c014dc741b38b7c64a18ae81b8dc61ba9a5b77e96'
            '18f8b607fa1b691c7a5f399a92542c67defeb9ef1ce1baef055228243fb14e87')
sha256sums_x86_64=('37a29020aa6bb183e4ffddb40dab42ec53e4b677bbb82e0fd79a3c3bc109d9d7'
                   '8f2ab16aa961ea05e0a2984c029bd89e515ea78a1f1d405adaf8682c10e2ccc9'
                   '3ee848d0af447e2ecb082eae6bf687d5f187d4635e1cec9ed14c1f597267aab1'
                   '9cb7120565627d620415c3d88450f06681c30f12a4acdb26c266b072cb2b1345')


prepare() {
	sed -i -e 's/Celestia \(.*\)/Celestia/g' -e 's/Space Simulator \(.*\)/Space Simulator/g' "${srcdir}/usr/share/applications/space.celestiaproject.celestia_qt6.desktop"
}

package() {
	cp -ra "${srcdir}/usr" "${pkgdir}/"
	cp -ra "${srcdir}/etc" "${pkgdir}/"

	ln -sf "/usr/bin/${_pkgname}-${_celestia_ui}" "${pkgdir}/usr/bin/${_pkgname}"
}
