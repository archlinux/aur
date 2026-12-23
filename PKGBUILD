# Maintainer: Kppqju77 <ju.adde-gmail-com>

_sdkint=4
_rev=4
_build=5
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
sha256sums=('c18fde67bf408fe2c2e8f83f12d00c6936d4319d5a3bdde27f3c72152e3d0c90'
            '32429dc9d233b7b570818f5413fe75ef423c7ce22fd6855a1dd1031166d4c725')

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
