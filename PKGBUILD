# Maintainer: Uthopik <https://aur.archlinux.org/account/Uthopik>

pkgname='pyswisseph'
_pyswe_tag='2.10.03.2'
_swe_ver='2.10.04'
pkgver='2.10.04'
pkgrel=1
pkgdesc='Python extension to the Swiss Ephemeris.'
arch=('i686' 'x86_64' 'aarch64')
license=('AGPL-3.0-only')
url='https://github.com/astrorigin/pyswisseph'
depends=('python' 'sqlite3')
makedepends=('git' 'cmake' 'python-setuptools')
conflicts=('pyswisseph3' 'pyswisseph-git')
provides=('pyswisseph')
source=("${pkgname}-${_pyswe_tag}.tar.gz::${url}/archive/refs/tags/v${_pyswe_tag}.tar.gz"
        "swisseph-${_swe_ver}.tar.gz::https://github.com/aloistr/swisseph/archive/refs/tags/v${_swe_ver}.tar.gz"
        "git+https://github.com/astrorigin/swephelp.git")
sha256sums=('c70ef4bc2526787146f8394eebbbdaa012eea9d9c32110b80e6eb5dfc9922e31'
            '2f249fe56dad5c9a98703dd931272460b2a89321b03b5f0c8c4757786e6c7651'
            'SKIP')

prepare() {
    local pkgdir_src="${srcdir}/${pkgname}-${_pyswe_tag}"

    rmdir "${pkgdir_src}/libswe" 2>/dev/null || true
    tar -xzf "swisseph-${_swe_ver}.tar.gz" --directory "${pkgdir_src}"
    mv "${pkgdir_src}/swisseph-${_swe_ver}" "${pkgdir_src}/libswe"

    rmdir "${pkgdir_src}/swephelp" 2>/dev/null || true
    mv "${srcdir}/swephelp" "${pkgdir_src}"

    # swisseph 2.10.04 eliminó SE_FNAME_DFT2 (dejó SE_FNAME_DFT y SE_FNAME_DFT3)
    python3 -c '
from pathlib import Path
p = Path("'"${pkgdir_src}/pyswisseph.c"'")
src = p.read_text(encoding="utf-8")
old = "    PyModule_AddStringConstant(m, \"FNAME_DFT2\", SE_FNAME_DFT2);"
new = (
    "#ifdef SE_FNAME_DFT2\n"
    "    PyModule_AddStringConstant(m, \"FNAME_DFT2\", SE_FNAME_DFT2);\n"
    "#endif"
)
assert old in src, "No se encontró la línea esperada en pyswisseph.c"
p.write_text(src.replace(old, new, 1), encoding="utf-8")
'
}


build() {
    cd "${srcdir}/${pkgname}-${_pyswe_tag}"
    make build
}

package() {
    cd "${srcdir}/${pkgname}-${_pyswe_tag}"
    python setup.py install --root="$pkgdir" || return 1
}
