# Maintainer: danieltetraquark
# Contributor: MediaArea.net SARL <Info@MediaArea.net> (original PKGBUILD included in the source files)
# The GUI is packaged separately as dvrescue-gui.

pkgname=dvrescue
pkgver=24.07
pkgrel=1
pkgdesc="Archivist-made software that supports data migration from DV tapes into digital files suitable for long-term preservation"
url="https://mediaarea.net/DVRescue"
license=('BSD-3-Clause')
arch=('x86_64')
depends=('libzen>=0.4.41' 'libmediainfo>=24.06' 'libavc1394' 'libiec61883' 'libraw1394'
         'ffmpeg' 'xmlstarlet' 'mediainfo' 'xxd' 'perl' 'bc' 'ttf-liberation')
optdepends=('curl: dvsampler downloading sample files'
            'unzip: dvsampler unpacking downloaded samples')
source=("https://mediaarea.net/download/source/${pkgname}/${pkgver}/${pkgname}_${pkgver}.tar.xz"
        "fix_tools_linux.patch")
sha256sums=('a2fbf5e1cbdaa6da16f0890520701510d923250e533dc80c88b56b859e64fafe'
            '17b575c39487ebd07f40586a36eca37e8cd6c49b89571d441e3886a17e363f87')

prepare() {
    cd "${srcdir}"
    # tools (written for macOS): GNU mktemp needs XXXX in the template, and add the Arch font path
    # (ffmpeg 7+ prints a harmless "image2 ... -update" warning in dvplay, left as is)
    patch --strip=1 --input="${srcdir}"/fix_tools_linux.patch

    cd "${srcdir}"/dvrescue/Project/GNU/CLI
    sh ./autogen
}

build() {
    cd "${srcdir}"/dvrescue/Project/GNU/CLI
    ./configure --prefix=/usr
    make
}

package() {
    cd "${srcdir}"/dvrescue/Project/GNU/CLI
    make DESTDIR="${pkgdir}" install

    install -D -m 0644 "${srcdir}"/dvrescue/LICENSE.txt "${pkgdir}"/usr/share/licenses/${pkgname}/LICENSE.txt
    install -D -m 0644 "${srcdir}"/dvrescue/tools/dvrescue.xsd "${pkgdir}"/usr/share/doc/${pkgname}/dvrescue.xsd
    install -D -m 0644 "${srcdir}"/dvrescue/History.txt "${pkgdir}"/usr/share/doc/${pkgname}/History.txt
}
