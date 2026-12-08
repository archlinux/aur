# Maintainer: Lumaku <lumaku@mailbox.org>
pkgname=python-ctc-segmentation-git
_pkgname=ctc-segmentation
pkgver=1.7.5.r4.ge9215bf
pkgrel=1
pkgdesc='Determine and align utterance segments within audio files using CTC'
arch=('x86_64')
url='https://github.com/lumaku/ctc-segmentation'
license=('Apache-2.0')
depends=('python' 'python-numpy')
optdepends=('sox: listen to audio segments')
makedepends=('git' 'cython' 'python-build' 'python-installer'
             'python-setuptools' 'python-wheel')
checkdepends=('python-pytest')
provides=('python-ctc-segmentation')
conflicts=('python-ctc-segmentation')
source=("${_pkgname}::git+${url}.git")
sha256sums=('SKIP')

pkgver() {
    cd "${_pkgname}"
    git describe --long --tags --abbrev=7 | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

build() {
    cd "${_pkgname}"
    python -m build --wheel --no-isolation
}

check() {
    cd "${_pkgname}"
    local _site
    _site="$(python -c 'import site; print(site.getsitepackages()[0])')"
    rm -rf test-dir
    python -m installer --destdir=test-dir dist/*.whl
    # importlib mode keeps the in-tree package (without compiled extension) off sys.path
    PYTHONPATH="${PWD}/test-dir${_site}" pytest -q --import-mode=importlib tests
}

package() {
    cd "${_pkgname}"
    python -m installer --destdir="${pkgdir}" dist/*.whl
    install -Dm644 LICENSE -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
