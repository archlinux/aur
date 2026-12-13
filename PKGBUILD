# Maintainer: Kppqju77 <ju.adde-gmail-com>

_arch=x86_64
_tag=google_apis_ps16k
pkgname=android-google-apis-ps16k-x86-64-system-image
pkgver=37.2_r07
pkgrel=1
pkgdesc="Android with Google APIs ${_arch} System Image with 16 KB page size, latest API"
arch=('any')
url='https://developer.android.com/guide/practices/page-sizes'
license=('LicenseRef-custom')
provides=("${pkgname}-${pkgver/_*/}")
conflicts=("${pkgname}-${pkgver/_*/}")
options=('!strip' '!debug')
source=("https://dl.google.com/android/repository/sys-img/google_apis/${_arch}-ps16k-${pkgver}.zip"
        "package.xml")
sha256sums=('02d2cdb501d11f70f318a2e542e8b997edb0d468855399d8c8efae22721b9b8c'
            '562fa7a34ea4a55b2d2684f67ea2f848abe40e272a00c651498b5c1dcf4b6a31')

package() {
  depends=('android-platform')
  optdepends=('qemu' 'libvirt')

  # Install files
  install -d -m 755 "${pkgdir}/opt/android-sdk/system-images/android-${pkgver/_*/}/${_tag}"
  cp -r "${_arch}" "${pkgdir}/opt/android-sdk/system-images/android-${pkgver/_*/}/${_tag}/"
  # Install license
  install -D -m 644 "package.xml" "${pkgdir}/usr/share/licenses/${pkgname}/package.xml"
  ln -s "/usr/share/licenses/${pkgname}/package.xml" \
    "${pkgdir}/opt/android-sdk/system-images/android-${pkgver/_*/}/${_tag}/${_arch}/"
}
