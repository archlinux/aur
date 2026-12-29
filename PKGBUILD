# Maintainer: raprism <ra.prism@gmail.com>

pkgname=nonpareil-plus
pkgver=1.1
pkgrel=1
pkgdesc='Microcode-level emulator for pre-Saturn HP calculators (HP-35 to HP-41, Voyagers, HP-75C)'
arch=('x86_64')
url='https://github.com/ericrechlin/nonpareil-plus'
license=('GPL-2.0-or-later'
         'GPL-3.0-only'
         'CC-BY-SA-2.5'
         'OFL-1.1'
         'BSD-2-Clause'
         'LicenseRef-nonpareil-plus')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libstdc++' 'libxcb' 'libxml2' 'qt6-base' 'qt6-multimedia')
makedepends=('cmake' 'ninja' 'python' 'python-pillow')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('c18c8730770b5679cbdb863f2fe56c428075e41374c2e7cd8f21aaf4a5f66bc5')

build() {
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
from collections import defaultdict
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
}, share)
pl.install_icons(pkgdir, defaultdict(int))  # the Git times are only used for the .deb
PYTHON

    install -d "${pkgdir}"/usr/{bin,share/licenses}
    ln -s "../lib/${pkgname}/${pkgname}" "${pkgdir}/usr/bin/${pkgname}"
    ln -s "../../lib/${pkgname}/LICENSES" "${pkgdir}/usr/share/licenses/${pkgname}"
    install -Dm644 "${pkgname}-${pkgver}"/{README,CHANGELOG,LICENSING}.md -t "${pkgdir}/usr/share/doc/${pkgname}/"
}
