# Maintainer: Kppqju77 <ju.adde-gmail-com>

_sdkint=27
_rev=3
_build=13750724
_fullrev="${_sdkint}.${_rev}.${_build}"
_alphabet=('' {b..z}) # r27, r27b, r27c...: no letter for x.0
pkgname="android-ndk-sbs-27"
pkgver="${_sdkint}_${_rev}"
pkgrel=1
pkgdesc="Android NDK (Side by Side), version 27"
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
sha256sums=('601246087a682d1944e1e16dd85bc6e49560fe8b6d61255be2829178c8ed15d9'
            '7550a161600ca8f0a59399e4d5ac0c1aa464e1dbe487c187fe1587206832369a')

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
