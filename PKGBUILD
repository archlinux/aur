# Maintainer: Torleif Skår <torleif.skaar AT gmail DOT com>
_pkgname=davinci
# Avoid name collision with davinci, the video editor
pkgname="python-${_pkgname}-drc"
pkgver=1.4.0
pkgrel=1
pkgdesc="Hierarchical DRC engine for large IC layouts"
arch=("x86_64")
url="https://github.com/IHP-GmbH/davinci"
license=('GPL-3.0-or-later')
depends=(
    "glibc"
    "libgcc"
    "libstdc++"
    "libgomp"
    "zlib"
    "python"
    "python-numpy"

)
makedepends=(
    "git"
    "gcc"
    "cython"
    "python-build"
    "python-installer"
    "python-wheel"
    "python-setuptools"
)
checkdepends=()
source=("$_pkgname::git+$url#tag=v${pkgver}")
b2sums=('16ad32b55cb0f8d1aac3f2bf12a65e41a16cd3aecd46958b5c98a53c94d9e18a216a59c1396fbfc69bee54a9363ffb8147950c4d2b27005d6b44a39dc2afc058')

prepare() {
    cd "$_pkgname"
    # calibrate.cpp uses INT_MAX/INT_MIN; we need climits for that
    sed -i '/#include <limits>/i #include <climits>' src/kernel/port/report/calibrate.cpp
}

build() {
    cd "$_pkgname"
    (
        cd python
        python -m build --wheel --no-isolation
    )
}

# TODO: Fix/Re-enable testing at some point
# check() {
#     cd "$_pkgname"
# 	pytest testing -v -n "auto"
# }

package() {
    cd "$_pkgname"

    (
        cd python
        python -m installer --destdir="$pkgdir" dist/*.whl
    )
}

# vim: set ts=4 sw=4 et:
