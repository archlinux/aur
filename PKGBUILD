# Maintainer: Daniel Korbelainen <officialpand@gmail.com>
# pkgver and sha256sums are set by CI (.github/workflows/release.yml) from the git tag.
pkgname=sniptext
pkgver=0.6.1
pkgrel=1
pkgdesc="Select a screen region, get its text in the clipboard"
arch=('any')
url="https://github.com/dkorbelainen/sniptext"
license=('MIT')
install=sniptext.install
depends=(
    'python'
    'python-numpy'
    'python-pillow'
    'python-pyyaml'
    'python-loguru'
    'python-pytesseract'
    'python-onnxruntime'
    'tesseract'
    'tesseract-data-eng'
    'libnotify'
)
optdepends=(
    'tesseract-data-rus: second reading of Russian text'
    'tesseract-data-ell: Greek language support'
    'tesseract-data-equ: Mathematical equations and symbols'
    'tesseract-data-jpn: Japanese language support'
    'tesseract-data-chi_sim: Chinese Simplified support'
    'slurp: region selection on wlroots compositors'
    'grim: screenshots on wlroots compositors'
    'gnome-screenshot: screenshots on GNOME'
    'spectacle: screenshots on KDE'
    'wl-clipboard: Wayland clipboard'
    'maim: X11 screenshots'
    'xclip: X11 clipboard'
)
makedepends=('python-build' 'python-installer' 'python-setuptools' 'python-wheel')
source=("$pkgname-$pkgver.tar.gz::$url/archive/v$pkgver.tar.gz")
sha256sums=('cb41085cdc7ebf6b91b5eca34b0862e832f5666c3f9dd2fd0b40672e8995ca24')

build() {
    cd "$pkgname-$pkgver"
    /usr/bin/python -m build --wheel --no-isolation
}

package() {
    cd "$pkgname-$pkgver"

    # Install only our wheel; rely on system/python deps from depends()
    /usr/bin/python -m installer --destdir="$pkgdir" dist/*.whl

    # Install license
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"

    # Install documentation
    install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"

    # Install desktop entry
    install -Dm644 sniptext.desktop "$pkgdir/usr/share/applications/$pkgname.desktop"

    # Install man page
    install -Dm644 man/sniptext.1 "$pkgdir/usr/share/man/man1/$pkgname.1"
}
