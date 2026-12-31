# Maintainer: TheFeelTrain <the@feeltra.in>
# Contributor: Josh Holmer <jholmer.in@gmail.com>

_plug=muxtools
pkgname=python-${_plug}-git
pkgver=0.4.3.5.gcea10d3
pkgrel=2
pkgdesc="Python Package: ${_plug} (GIT version)"
arch=('any')
url='https://github.com/Jaded-Encoding-Thaumaturgy/muxtools'
license=('MIT')
depends=(
    'python-ass'
    'python-fontcollector'
    'python-langcodes'
    'python-mkvinfo'
    'python-py7zr'
    'python-pydantic'
    'python-pymediainfo'
    'python-pyparsebluray'
    'python-requests'
    'python-rich'
    'python-typed-ffmpeg-compatible3'
    'python-videotimestamps'
    'python-wget'
    'python-py-cpuinfo2'
)
makedepends=(
    'git'
    'python-build'
    'python-wheel'
    'python-installer'
    'python-setuptools'
    'python-hatchling'
    'python-versioningit'
)
provides=("python-${_plug}")
conflicts=("python-${_plug}")
source=("${_plug}::git+https://github.com/Jaded-Encoding-Thaumaturgy/muxtools.git")
sha256sums=('SKIP')

pkgver() {
    cd "${_plug}"
    echo "$(git describe --long --tags | tr - . | tr -d v)"
}

build() {
    cd "${_plug}"
    python -m build --wheel --no-isolation
}

package() {
    cd "${_plug}"
    python -m installer --destdir="${pkgdir}" dist/*.whl
    install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
