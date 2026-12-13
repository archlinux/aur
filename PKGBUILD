# Maintainer: Kppqju77 <ju.adde-gmail-com>

_sdkint=3
_rev=31
_build=6
_fullrev="${_sdkint}.${_rev}.${_build}"
pkgname="android-sdk-cmake-3"
pkgver="${_fullrev}"
pkgrel=1
pkgdesc="Android CMake, version 3"
arch=('x86_64')
url="https://developer.android.com/studio/index.html"
license=('LicenseRef-custom')
depends=('glibc' 'libgcc' 'bash')
provides=("android-sdk-cmake=${_fullrev}" "android-sdk-cmake-${_fullrev}")
conflicts=("android-sdk-cmake-${_fullrev}")
options=('!strip' '!debug')
source=("https://dl.google.com/android/repository/cmake-${_fullrev}-linux.zip"
        "package.xml")
sha256sums=('ce136bb4b02580b36e53d9ccfe5275069655e6ef7d46d6fe2fcf88cfdf8fb761'
            '295b9dc780d17ac03e4bb5b39019af8fc53a80592244ffda71c23ad6cfa6bac0')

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
