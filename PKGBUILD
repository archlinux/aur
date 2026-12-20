# Maintainer: danieltetraquark
# Contributor: MediaArea.net SARL <Info@MediaArea.net> (original PKGBUILD included in the source files)

pkgname=dvrescue-gui
pkgver=24.07
pkgrel=1
pkgdesc="Archivist-made software that supports data migration from DV tapes into digital files suitable for long-term preservation (GUI)"
url="https://mediaarea.net/DVRescue"
license=('BSD-3-Clause')
arch=('x86_64')
# the GUI runs the dvrescue CLI and its tools (dvpackager, dvplay, dvloupe) from PATH
depends=("dvrescue>=${pkgver}" 'ffmpeg' 'qwt-qt5'
         'qt5-base' 'qt5-declarative' 'qt5-multimedia' 'qt5-quickcontrols' 'qt5-quickcontrols2'
         'qt5-svg' 'qt5-graphicaleffects')
# ffmpeg.pri links -lasound and -lfreetype explicitly
makedepends=('alsa-lib' 'freetype2')
source=("https://mediaarea.net/download/source/dvrescue/${pkgver}/dvrescue_${pkgver}.tar.xz"
        "fix_ffmpeg8_no_postproc.patch")
sha256sums=('a2fbf5e1cbdaa6da16f0890520701510d923250e533dc80c88b56b859e64fafe'
            '1a093afea579dc111c0ce11995b910b7c3b78fc965b9a73e4d34442da3a3437a')

prepare() {
    cd "${srcdir}"
    # ffmpeg 8+: libpostproc was removed, and the GUI does not use it
    patch --strip=1 --input="${srcdir}"/fix_ffmpeg8_no_postproc.patch

    mkdir "${srcdir}"/dvrescue/Source/GUI/dvrescue/build
}

build() {
    cd "${srcdir}"/dvrescue/Source/GUI/dvrescue/build
    # USE_SYSTEM: use the system qwt, FFMPEG: use the system ffmpeg (see ffmpeg.pri)
    export USE_SYSTEM=true FFMPEG=/usr
    qmake-qt5 -recursive ../dvrescue.pro
    make
}

package() {
    install -D -m 0755 "${srcdir}"/dvrescue/Source/GUI/dvrescue/build/dvrescue/dvrescue "${pkgdir}"/usr/bin/dvrescue-gui
    install -D -m 0644 "${srcdir}"/dvrescue/LICENSE.txt "${pkgdir}"/usr/share/licenses/${pkgname}/LICENSE.txt
    install -D -m 0644 "${srcdir}"/dvrescue/History.txt "${pkgdir}"/usr/share/doc/${pkgname}/History.txt

    install -D -m 0644 "${srcdir}"/dvrescue/Source/GUI/dvrescue/dvrescue/icons/icon.png "${pkgdir}"/usr/share/pixmaps/dvrescue.png
    install -D -m 0644 "${srcdir}"/dvrescue/Project/GNU/GUI/dvrescue-gui.desktop "${pkgdir}"/usr/share/applications/dvrescue-gui.desktop
    install -D -m 0644 "${srcdir}"/dvrescue/Project/GNU/GUI/dvrescue-gui.metainfo.xml "${pkgdir}"/usr/share/metainfo/dvrescue-gui.metainfo.xml
}
