# Maintainer: Knut <kemehus at gmail dot com>
# Contributor: Simon <thelinuxguy @ freenode>
# Contributor: Garrett <floft.net/contact>

pkgname=openlp-git
_pkgbase=openlp
pkgver=4.0a2.r12.g19743f9cf
pkgrel=1
pkgdesc="Church presentation and lyrics projection software."
arch=('any')
url='https://openlp.org/'
license=('GPL-3.0-or-later')
provides=('openlp')
conflicts=('openlp')
makedepends=(
  'git'
  'python-build'
  'python-installer'
  'python-hatchling'
  'python-hatch-vcs'
  'qt6-tools'
)
depends=(
  'python>=3.10'
  'python-alembic'
  'python-beautifulsoup4'
  'python-chardet'
  'python-distro'
  'python-flask'
  'python-flask-cors'
  'python-lxml'
  'python-mako'
  'python-packaging'
  'python-platformdirs'
  'python-pyicu'
  'python-qrcode'
  'python-requests'
  'python-sqlalchemy'
  'python-waitress'
  'python-websocket-client'
  'python-websockets'
  'python-qtawesome'
  'pyside6>=6.7'
  'qt6-multimedia'
  'qt6-multimedia-ffmpeg'
  'qt6-webengine'
)
optdepends=(
  'libreoffice: display Impress presentations'
  'python-qdarkstyle: dark theme support'
  'python-pymupdf: display PDFs'
  'python-pysword: import SWORD bibles'
  'python-pyenchant: spell checking support'
  'python-pyodbc: import OPS Pro / WorshipCenter Pro / MediaShout databases'
  'python-mysql-connector: use a MySQL/MariaDB database'
  'python-psycopg2: use a PostgreSQL database'
  'nuspell: spell-check backend (recommended)'
  'aspell: alternative spell-check backend (also install matching aspell-<lang> dict)'
  'hspell: Hebrew spell checking support'
  'libvoikko: Finnish spell checking and grammar support'
)
install=openlp.install
source=(
  "$_pkgbase::git+https://gitlab.com/openlp/openlp.git"
  'openlp.sh'
  'qt6.12-compat.patch'
)
sha256sums=(
  'SKIP'
  '19c2f3c622585bf308efc259013fb5518feaf8cf14b51613e1e71778fcc2e8cf'
  '3932d66929b8436b2237e28c624ca5a43f3ae797d9a83c471acf589ea5c4a978'
)

pkgver() {
  cd "$_pkgbase"
  git describe --long --tags 2>/dev/null |
    sed 's/^OpenLP_//;s/\([^-]*-g\)/r\1/;s/-/./g' ||
    printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

prepare() {
  cd "$srcdir/$_pkgbase"
  # PySide6 6.12 compatibility (upstream MR !943); drop once merged
  patch -Np1 -i "$srcdir/qt6.12-compat.patch"
  # resources.py is tracked but also gitignored, so hatchling drops it from the wheel
  sed -i '\|^openlp/core/resources\.py$|d' .gitignore
}

build() {
  cd "$srcdir/$_pkgbase"
  rm -rf dist/
  python -m build --wheel --no-isolation
}

package() {
  cd "$srcdir/$_pkgbase"
  shopt -s nullglob

  python -m installer --destdir="$pkgdir" dist/*.whl

  install -Dm0755 "$srcdir/openlp.sh" "$pkgdir/etc/profile.d/openlp.sh"
  install -Dm0644 "resources/openlp.desktop" "$pkgdir/usr/share/applications/openlp.desktop"
  install -Dm0644 "resources/images/openlp-logo.svg" "$pkgdir/usr/share/pixmaps/openlp.svg"
  install -Dm0644 "resources/images/openlp-logo-48x48.png" "$pkgdir/usr/share/pixmaps/openlp.png"

  # Install translations
  local tsrcdir="resources/i18n"
  local tdestdir="$pkgdir/usr/share/$_pkgbase/i18n"
  install -d "$tdestdir"

  # qt6-tools does not install a plain `lconvert` in PATH (that one is from qt5-tools)
  for file in "$tsrcdir"/*.ts; do
    /usr/lib/qt6/bin/lconvert -i "$file" -o "$tdestdir/$(basename "$file" .ts).qm"
  done
}
