# Maintainer: Kppqju77 <ju.adde-gmail-com>

_arch=x86_64
_tag=google_apis_ps16k
pkgname=android-google-apis-ps16k-x86-64-system-image
pkgver=37.2_r08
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
sha256sums=('8bf8fcad1ef51190e7abe80292dc00221559fac556efd4aaa04c6acb2ce25f79'
            '4108a36fbc8ae19748cef265d3ffcf261f47cc7b0bba64827040d12250cf5f32')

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
