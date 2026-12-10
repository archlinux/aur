# Maintainer: Relish0171 <aur.such581@aleeas.com>
_basename=beets-filetote
pkgname=${_basename}-bin
pkgver=1.3.8
pkgrel=1
pkgdesc="A plugin for beets that moves non-music files during import & other operations."
arch=('any')
url="https://github.com/gtronset/beets-filetote"
license=('MIT')
depends=('python>=3.10'
    'python-mediafile'
    'beets')
makedepends=('python-installer')
source=("${url}/releases/download/v${pkgver}/beets_filetote-${pkgver}-py3-none-any.whl")
noextract=("${source[@]##*/}")
sha256sums=('e5ad70d9766e2e86c6b267ed8d787167100d535ae1422d5d74ad293b2c95f681')

package() {
    python -m installer --destdir="${pkgdir}" "${srcdir}"/*.whl

    install -Dm644 "${pkgdir}"/usr/lib/python*/site-packages/beets_filetote-"${pkgver}".dist-info/licenses/LICENSE \
        "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"

    rm -f "${pkgdir}"/usr/lib/python*/site-packages/beetsplug/__init__.py
    rm -f "${pkgdir}"/usr/lib/python*/site-packages/beetsplug/__pycache__/__init__.cpython-*.opt-*.pyc
    rm -f "${pkgdir}"/usr/lib/python*/site-packages/beetsplug/__pycache__/__init__.cpython-*.pyc
    rm -f "${pkgdir}"/usr/lib/python*/site-packages/beetsplug/py.typed
}
