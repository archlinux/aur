# Maintainer: Kppqju77 <ju.adde-gmail-com>

_rev=3
_sdkint=26
_build=11579264
_fullrev="${_sdkint}.${_rev}.${_build}"
_alphabet=('' {b..z}) # r27, r27b, r27c...: no letter for x.0
pkgname="android-ndk-sbs-26"
pkgver="${_sdkint}_${_rev}"
pkgrel=1
pkgdesc="Android NDK (Side by Side), version 26"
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
sha256sums=('eefeafe7ccf177de7cc57158da585e7af119bb7504a63604ad719e4b2a328b54'
            '0ca6e200852d098357b7f38cdd3232d84df8260f9c7a448278a099f74110ea4d')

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
