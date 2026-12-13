# Maintainer: Kppqju77 <ju.adde-gmail-com>

_sdkint=29
_rev=0
_build=14206865
_fullrev="${_sdkint}.${_rev}.${_build}"
_alphabet=('' {b..z}) # r27, r27b, r27c...: no letter for x.0
pkgname="android-ndk-sbs-29"
pkgver="${_sdkint}_${_rev}"
pkgrel=1
pkgdesc="Android NDK (Side by Side), version 29"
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
sha256sums=('4abbbcdc842f3d4879206e9695d52709603e52dd68d3c1fff04b3b5e7a308ecf'
            '59cad45c9fd7852bcf198bc5630473b485f90f1f24914ce06ba60f37b2f3937e')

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
