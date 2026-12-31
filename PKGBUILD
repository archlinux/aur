# Maintainer: cypress-exe
# Contributor: AlexDevFlow <107987666+AlexDevFlow@users.noreply.github.com>
#
# Stable package: tracks tagged GitHub releases. A daily job in the
# maintainer's packaging repo bumps `pkgver` and pushes this to the AUR.
# For the bleeding edge see `fileconverter-git`.
pkgname=fileconverter
pkgver=1.4.1
pkgrel=2
pkgdesc="Right-click file conversion for your Linux file manager (ffmpeg / ImageMagick / LibreOffice)"
arch=('any')
url="https://github.com/AlexDevFlow/Media-Converter"
license=('GPL-3.0-or-later')
install=fileconverter.install
depends=(
  'python'
  'python-yaml'
  'ffmpeg'
  'imagemagick'
)
optdepends=(
  'python-gobject: GTK progress and settings windows'
  'gtk4: GTK progress and settings windows'
  'libadwaita: GTK progress and settings windows'
  'tk: fallback GUI when GTK is unavailable'
  'ghostscript: PDF processing'
  'libreoffice-still: document conversions (docx, xlsx, pptx, epub, ...)'
  'python-nautilus: right-click menu in Nautilus (GNOME)'
)
makedepends=('python-build' 'python-installer' 'python-wheel' 'python-setuptools')
source=("$pkgname-$pkgver.tar.gz::https://github.com/AlexDevFlow/Media-Converter/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('1da6af081add865325fb4ebdb4573f3ab96b0bd431cbaf50d75ab05f8bf92c93')

prepare() {
  cd "Media-Converter-$pkgver"
  # The setup script only looks for Nautilus 4.0 and 3.0, but Arch has 4.1, so
  # it skipped GNOME Files. Harmless once fixed upstream; the grep stops the
  # build if this line changes and 4.1 still isn't handled.
  sed -i 's/require_version("Nautilus", "4.0")/require_version("Nautilus", "4.1")/' \
    fileconverter/integration/install.py
  grep -qF '"4.1"' fileconverter/integration/install.py
}

build() {
  cd "Media-Converter-$pkgver"
  python -m build --wheel --no-isolation
}

package() {
  cd "Media-Converter-$pkgver"
  python -m installer --destdir="$pkgdir" dist/*.whl

  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}

# fileconverter.install sets up the right-click menus on install and removes
# them on uninstall.
