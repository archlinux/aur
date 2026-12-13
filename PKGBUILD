# Maintainer: Kppqju77 <ju.adde-gmail-com>

_arch=x86_64
_tag=google_apis_playstore_ps16k
pkgname=android-google-apis-playstore-ps16k-x86-64-system-image
pkgver=37.2_r07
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
sha256sums=('ddcc2271a79c18eec4a74a38fb398f8980830641defdbeade920396a7e42bb1c'
            '4a15dca4d5670ab31ff8ccbdf084c737ab7f060b829a0e8d915c347ae7140523')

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
