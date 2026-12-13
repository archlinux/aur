# Maintainer: Kppqju77 <ju.adde-gmail-com>

_sdkint=30
_rev=0
_build=16248370
_fullrev="${_sdkint}.${_rev}.${_build}"
_alphabet=('' {b..z}) # r27, r27b, r27c...: no letter for x.0
pkgname="android-ndk-sbs-30"
pkgver="${_sdkint}_${_rev}"
pkgrel=1
pkgdesc="Android NDK (Side by Side), version 30"
arch=('x86_64')
url="https://developer.android.com/studio/index.html"
license=('LicenseRef-custom')
depends=('glibc' 'libgcc' 'zlib' 'bash')
optdepends=('python: simpleperf and helper scripts'
            'perl: scan-build static analyzer')
provides=("android-sdk-ndk=${_fullrev}" "android-ndk-sbs-${_fullrev}")
conflicts=("android-ndk-sbs-${_fullrev}")
options=('!strip' '!debug' 'staticlibs') # keep the NDK's .a files (makepkg drops a .a that has a matching .so)
source=("https://dl.google.com/android/repository/android-ndk-r${_sdkint}${_alphabet[${_rev}]}-linux.zip"
        "package.xml")
sha256sums=('753611f410d002cfcd3f3dc2ef49aad532089d3180b436c060a90bf0fcb64df2'
            'fe7263df3122ef5e99110c24006ab0928b8eebcb8088ae8a1caebef2073f4e3c')

package() {
    # Install files
    mkdir -p "${pkgdir}/opt/android-sdk/ndk/"
    cp -dpr --no-preserve=ownership "${srcdir}/android-ndk-r${_sdkint}${_alphabet[${_rev}]}" "${pkgdir}/opt/android-sdk/ndk/${_fullrev}"
    chmod -R ugo+rX "${pkgdir}/opt"
    # Install license
    install -D -m 644 "package.xml" "${pkgdir}/usr/share/licenses/${pkgname}/package.xml"
    ln -s "/usr/share/licenses/${pkgname}/package.xml" \
        "${pkgdir}/opt/android-sdk/ndk/${_fullrev}/"
}
