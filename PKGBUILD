# Maintainer: Kppqju77 <ju.adde-gmail-com>

_sdkint=28
_rev=2
_build=13676358
_fullrev="${_sdkint}.${_rev}.${_build}"
_alphabet=('' {b..z}) # r27, r27b, r27c...: no letter for x.0
pkgname="android-ndk-sbs-28"
pkgver="${_sdkint}_${_rev}"
pkgrel=1
pkgdesc="Android NDK (Side by Side), version 28"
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
sha256sums=('dfb20d396df28ca02a8c708314b814a4d961dc9074f9a161932746f815aa552f'
            'de7942c667fea2fa52d584d3460a2639b49e8a3c485a85a284f5b4182ea9ac84')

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
