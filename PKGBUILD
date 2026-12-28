# Maintainer: raprism <ra.prism@gmail.com>

pkgname=nonpareil-plus
pkgver=1.0
pkgrel=2
pkgdesc='Microcode-level emulator for pre-Saturn HP calculators (HP-35 to HP-41, Voyagers, HP-75C)'
arch=('x86_64')
url='https://github.com/ericrechlin/nonpareil-plus'
license=('GPL-2.0-or-later'
         'GPL-2.0-only'
         'GPL-3.0-only'
         'CC-BY-SA-2.5'
         'OFL-1.1'
         'BSD-2-Clause'
         'LicenseRef-nonpareil-plus')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libpulse' 'libstdc++' 'libxml2' 'qt6-base')
makedepends=('cmake' 'ninja' 'python' 'python-pillow')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('776f461105d1bbce474669dc2828ee4c17869f909796a44664c0293d711d03df')

prepare() {
    cd "${pkgname}-${pkgver}"
    # libxml2 2.15 ships SAX.h as an empty stub, its contents are in parser.h
    sed -i 's|<libxml/SAX.h>|<libxml/parser.h>|' src/{calcdef,proc,state_read}.c
    # Qt sets the user's locale, but the core reads numbers with strtod(): with a
    # decimal comma most calculators would be missing
    sed -i -e 's|^#include <csignal>$|&\n#include <clocale>|' \
        -e 's|^  QApplication app(argc, argv);$|&\n  std::setlocale(LC_NUMERIC, "C");|' native/qt/main.cpp
    grep -q 'setlocale(LC_NUMERIC' native/qt/main.cpp
}

build() {
    # keep the build path out of __FILE__ strings
    CFLAGS+=" -fmacro-prefix-map=${srcdir}=."
    CXXFLAGS+=" -fmacro-prefix-map=${srcdir}=."

    # Python3_EXECUTABLE: do not pick up a conda/pyenv python from PATH
    local _options=(
        -G Ninja
        -DCMAKE_BUILD_TYPE=None
        -DCMAKE_INSTALL_PREFIX=/usr
        -DNP_QT=ON
        -DNP_NO_CCACHE=ON
        -DNP_FAST_LINKER=OFF
        -DPython3_EXECUTABLE=/usr/bin/python
        -Wno-dev
    )
    cmake -S "${pkgname}-${pkgver}" -B build "${_options[@]}"
    # the default target would also build about 200 test programs
    cmake --build build --target nonpareil-plus prepared-assets
}

package() {
    # There is no install target: use the file list, desktop entry, MIME types
    # and icons of upstream's .deb packager, in the same layout as the .deb.
    /usr/bin/python - "${pkgname}-${pkgver}" build/native/qt/nonpareil-plus "${pkgdir}" <<'PYTHON'
import sys
from pathlib import Path

source, exe, pkgdir = (Path(arg).resolve() for arg in sys.argv[1:])
sys.path.insert(0, str(source / 'tools'))
import package_linux as pl

pl.qt_notices = dict  # Qt is not bundled, and the text is read from a Debian path
share = pkgdir / 'usr/share'
pl.write_tree(pl.payload(exe, source / 'build/all-calculators'), pkgdir / 'usr/lib' / pl.PROGRAM)
pl.write_tree({
    f'applications/{pl.PROGRAM}.desktop': pl.desktop_entry(pl.PROGRAM),
    f'mime/packages/{pl.PROGRAM}.xml': pl.mime_packages(),
    **{f'icons/hicolor/{size}x{size}/apps/{pl.PROGRAM}.png': data
       for size, data in pl.icon_files().items()},
}, share)
PYTHON

    install -d "${pkgdir}"/usr/{bin,share/licenses}
    ln -s "../lib/${pkgname}/${pkgname}" "${pkgdir}/usr/bin/${pkgname}"
    ln -s "../../lib/${pkgname}/LICENSES" "${pkgdir}/usr/share/licenses/${pkgname}"
    install -Dm644 "${pkgname}-${pkgver}"/{README,CHANGELOG,LICENSING}.md -t "${pkgdir}/usr/share/doc/${pkgname}/"
}
