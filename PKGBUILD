# Maintainer: Kppqju77 <ju.adde-gmail-com>

_sdkint=4
_rev=1
_build=2
_fullrev="${_sdkint}.${_rev}.${_build}"
pkgname="android-sdk-cmake-4"
pkgver="${_fullrev}"
pkgrel=1
pkgdesc="Android CMake, version 4"
arch=('x86_64')
url="https://developer.android.com/studio/index.html"
license=('LicenseRef-custom')
depends=('glibc' 'libgcc' 'bash')
provides=("android-sdk-cmake=${_fullrev}" "android-sdk-cmake-${_fullrev}")
conflicts=("android-sdk-cmake-${_fullrev}")
options=('!strip' '!debug')
source=("https://dl.google.com/android/repository/cmake-${_fullrev}-linux.zip"
        "package.xml")
sha256sums=('46bda18f0f3c28a55f88da4ba05fec21abe3d9bca0a78a8b18d444987b3dc817'
            'fb672f32aeea6cbe6653119ffd8956779b19fbc8a663cbaec8bd87cf8329dbde')

package() {
    # Install files
    # Copy the extracted files only: srcdir also holds symlinks to the sources (zip, package.xml)
    mkdir -p "${pkgdir}/opt/android-sdk/cmake/${_fullrev}"
    cp -dpr --no-preserve=ownership "${srcdir}"/{bin,doc,share,source.properties} "${pkgdir}/opt/android-sdk/cmake/${_fullrev}/"
    chmod -R ugo+rX "${pkgdir}/opt"
    # Install license
    install -D -m 644 "package.xml" "${pkgdir}/usr/share/licenses/${pkgname}/package.xml"
    ln -s "/usr/share/licenses/${pkgname}/package.xml" \
        "${pkgdir}/opt/android-sdk/cmake/${_fullrev}/"
}
