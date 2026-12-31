# Maintainer: Cyril Meysson <archlinux at cyrilmeysson dot com>
pkgname='acoustica-plugins'
pkgver=8.1.4
_debrev=1
pkgrel=1
pkgdesc='Acon Digital Acoustica audio plug-ins (VST3/LV2)'
arch=('x86_64')
url='https://acondigital.com/acoustica8-linux/'
license=('LicenseRef-Proprietary')
depends=('libatomic' 'libgomp' 'pango' 'libglvnd' 'fontconfig' 'cairo' 'harfbuzz' 'curl' 'zlib' 'glib2' 'alsa-lib' 'freetype2' 'vulkan-icd-loader')
makedepends=('patchelf')
options=('!debug')
source=("https://downloads.acondigital.com/acoustica-plugins_${pkgver}-${_debrev}_amd64.deb")
sha256sums=(73353b136986d7da494bee636c1935f639af4f29f759b139854f583f47c7daf6)

package() {
    # Extract .deb package
    cd "$srcdir"
    bsdtar -xf "acoustica-plugins_${pkgver}-${_debrev}_amd64.deb"
    bsdtar -xf data.tar.* -C "$pkgdir"

    # Prevent vulkan loader to run in /opt
    find "$pkgdir/usr/lib/lv2" "$pkgdir/usr/lib/vst3" \
    -type f -name *.so -exec patchelf --remove-rpath {} +

    # Install licence in correct destination
    install -d "${pkgdir}/usr/share/licenses/${pkgname}"
    mv "${pkgdir}/usr/share/doc/acoustica-plugins/EULA_en.rtf" \
       "${pkgdir}/usr/share/doc/acoustica-plugins/copyright" \
       "${pkgdir}/usr/share/licenses/${pkgname}"

    # Remove empty doc folder
    rmdir "${pkgdir}/usr/share/doc/acoustica-plugins"
}
