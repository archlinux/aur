# Maintainer: Rubin Simons <me@rubin55.org>

pkgname=tidal-dl-ng
_pkgname=${pkgname//-/_}
pkgver=0.33.0
pkgrel=6
pkgdesc='A tool for downloading music and albums from TIDAL'
arch=(any)
url='https://archive.org/details/tidal_dl_ng-0.33.0.tar'
license=(AGPL-3.0-only)
depends=(
    'python'
    'pyqtdarktheme'
    'pyside6'
    'python-ansi2html'
    'python-coloredlogs'
    'python-dataclasses-json'
    'python-m3u8'
    'python-mutagen'
    'python-pathvalidate'
    'python-pycryptodome'
    'python-python-ffmpeg'
    'python-requests'
    'python-rich'
    'python-tidalapi'
    'python-toml'
    'python-typer'
    'qt6-svg'
)
makedepends=(
    'python-build'
    'python-installer'
    'python-poetry-core'
)
source=(
    "https://archive.org/download/tidal_dl_ng-${pkgver}.tar/tidal_dl_ng-${pkgver}.tar.gz"
    "tidal-dl-ng"
    "tidal-dl-ng-gui"
    "tidal-dl-ng.desktop"
    "fix-update-check-and-search.patch"
    "enable-pkce-login-flow.patch"
    "add_track_volume_num_optional_dash.patch"
)
sha256sums=('ace332c674fbb959cc6e7ebbf0316da80bb8f9473954519ca862348f1a659e97'
            '1d2f9b06b7bba762f9a8770b163e001e5044a38b9d5befa8ea44fa3c98bcf172'
            'ecdc2868d0df9fa41e3bca50f3f0bcfede7543b54700f45b2095b9662da6dd9c'
            'd31967428982ea704f7111959faa821772ddcc5290f06350b4209615d08c27d0'
            '0acf6f728735745fbe15e6dd08e56ee93ffbea6f2807e7fba1acd99fc5831eab'
            '61e523beb216ea2f9dcdb5fa06385469243c3d33c5ed1415cec238d291c52c41'
            '1c44ba1b534f81e8657dab2e3999210a5bee11151cc49dd76ac05733eac2c00d')

prepare() {
    cd "$_pkgname-$pkgver"
    rm -rf dist
    patch -Np1 -i "$srcdir/fix-update-check-and-search.patch"
    patch -Np1 -i "$srcdir/enable-pkce-login-flow.patch"
    patch -Np1 -i "$srcdir/add_track_volume_num_optional_dash.patch"
}

build() {
    cd "$_pkgname-$pkgver"
    python -m build --wheel --no-isolation
}

package() {
    cd "$_pkgname-$pkgver"
    python -m installer --destdir="$pkgdir" dist/*.whl

    # Install scripts
    install -Dm755 "${srcdir}/tidal-dl-ng" "${pkgdir}/usr/bin/tidal-dl-ng"
    install -Dm755 "${srcdir}/tidal-dl-ng-gui" "${pkgdir}/usr/bin/tidal-dl-ng-gui"

    # Install desktop file and icon
    install -Dm755 "${srcdir}/tidal-dl-ng.desktop" "${pkgdir}/usr/share/applications/tidal-dl-ng.desktop"
    install -Dm644 "${pkgdir}/usr/lib/python3.14/site-packages/tidal_dl_ng/ui/icon512.png" "${pkgdir}/usr/share/pixmaps/tidal-dl-ng.png"
}
