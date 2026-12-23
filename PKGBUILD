# Maintainer: Kppqju77 <ju.adde-gmail-com>

_arch=x86_64
_tag=google_apis_playstore_ps16k
pkgname=android-google-apis-playstore-ps16k-x86-64-system-image
pkgver=37.2_r08
pkgrel=1
pkgdesc="Android with Google APIs and Play Store ${_arch} System Image with 16 KB page size, latest API"
arch=('any')
url='https://developer.android.com/guide/practices/page-sizes'
license=('LicenseRef-custom')
provides=("${pkgname}-${pkgver/_*/}")
conflicts=("${pkgname}-${pkgver/_*/}")
options=('!strip' '!debug')
source=("https://dl.google.com/android/repository/sys-img/google_apis_playstore/${_arch}-playstore-ps16k-${pkgver}.zip"
        "package.xml")
sha256sums=('8bb8d4d1a94319c78456d2aa1671db30791e23f2d7f804b768aaf0ecabb526a3'
            '39742cbd8aa9a3243f82c96b298c465b0d40eedd778111b2b5653062e98732ab')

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
