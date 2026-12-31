# Maintainer: Cyril Meysson <archlinux at cyrilmeysson dot com>
pkgname='acoustica'
pkgver=8.1.4
_debrev=1
pkgrel=1
pkgdesc='Acon Digital audio editor'
arch=('x86_64')
url='https://acondigital.com/acoustica8-linux/'
license=('LicenseRef-Proprietary')
depends=('libatomic' 'libgomp' 'hicolor-icon-theme' 'pango' 'libglvnd' 'fontconfig' 'cairo' 'harfbuzz' 'curl' 'zlib' 'glib2' 'alsa-lib' 'freetype2' 'vulkan-icd-loader')
makedepends=('patchelf')
optdepends=(
'ffmpeg: open AAC, M4A, MP4, and video audio tracks'
'libburn: CD burning support'
'acoustica-plugins: Acon Digital Acoustica audio plug-ins (VST3/LV2)'
)
options=('!debug')
source=("https://downloads.acondigital.com/acoustica_${pkgver}-${_debrev}_amd64.deb")
sha256sums=(91fd615350fdd6550027cf17df031746604974314c3917bb331b9ce0977f5d88)

package() {
    # Extract .deb package
    cd "$srcdir"
    bsdtar -xf "acoustica_${pkgver}-${_debrev}_amd64.deb"
    bsdtar -xf data.tar.* -C "$pkgdir"

    # Prevent vulkan loader to run in /opt
    patchelf --remove-rpath "${pkgdir}/usr/lib/acoustica/Acoustica Crash Reporter"
    patchelf --remove-rpath "${pkgdir}/usr/lib/acoustica/PlugInValidation"
    patchelf --remove-rpath "${pkgdir}/usr/lib/vst3/Acon Digital/Acoustica8ARA.vst3/Contents/${arch}-linux/Acoustica8ARA.so"

    # Install licence in correct destination
    install -d "${pkgdir}/usr/share/licenses/${pkgname}"
    mv "${pkgdir}/usr/share/doc/acoustica/EULA_en.rtf" \
       "${pkgdir}/usr/share/doc/acoustica/copyright" \
       "${pkgdir}/usr/share/licenses/${pkgname}"

    # Remove empty doc folder
    rmdir "${pkgdir}/usr/share/doc/acoustica"
    rmdir "${pkgdir}/usr/share/doc"
}
