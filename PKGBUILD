# Maintainer: JJDizz1L <jjdizz1l@proton.me>
# Contributor: maryext <me@mary.my.id>

pkgname=helium-widevine
pkgdesc='A browser plugin designed for the viewing of premium video content (for Helium Browser)'
pkgver=4.10.3112.0
_release_id=acqexsh26ysyu3zxeotqtsp63idq
_file_id=ad7kyx4q7wx7xknykmkbonbbmnwq
pkgrel=1
epoch=1
arch=('x86_64')
url='https://www.widevine.com/'
license=('custom')
options=('!strip')
depends=('gcc-libs' 'glib2' 'glibc' 'nspr' 'nss' 'helium-browser-bin')
source=("https://www.google.com/dl/release2/chrome_component/${_release_id}_${pkgver}/oimompecagnajdejgnnjijobebaeigek_${pkgver}_linux64_${_file_id}.crx3")
sha256sums=('1bf1f200dcccd461b2d029d000d0fcf800f0571c932db31467b9d5d301e0a98f')

package() {
  install -Dm755 "${srcdir}/_platform_specific/linux_x64/libwidevinecdm.so" \
    "${pkgdir}/opt/helium-browser-bin/WidevineCdm/_platform_specific/linux_x64/libwidevinecdm.so"
  install -Dm644 "${srcdir}/manifest.json" \
    "${pkgdir}/opt/helium-browser-bin/WidevineCdm/manifest.json"
  install -Dm644 "${srcdir}/LICENSE" \
    "${pkgdir}/opt/helium-browser-bin/WidevineCdm/LICENSE"
  install -Dm644 "${srcdir}/LICENSE" \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"

  # backward compatibility
  ln -s WidevineCdm/_platform_specific/linux_x64/libwidevinecdm.so "$pkgdir/opt/helium-browser-bin/libwidevinecdm.so"
}
