# Maintainer: agony <27015 at riseup dot net>

pkgname=nomm
pkgver=0.16.0
pkgrel=2
pkgdesc='Modern Linux-first mod manager'
arch=('any')
url='https://github.com/NOMM-Team/nomm-app'
license=('GPL-3.0-only AND CC0-1.0')
depends=(
  '7zip'
  'gdk-pixbuf2'
  'glib2'
  'gtk4'
  'hicolor-icon-theme'
  'libadwaita'
  'libnotify'
  'pango'
  'python'
  'python-cairo'
  'python-dulwich'
  'python-gobject'
  'python-packaging'
  'python-rarfile'
  'python-requests'
  'python-vdf'
  'python-yaml'
  'unrar'
)
makedepends=(
  'gettext'
  'python-build'
  'python-installer'
  'python-setuptools'
  'python-setuptools-scm'
  'python-wheel'
)
checkdepends=('python-pytest')
optdepends=('webp-pixbuf-loader: show game art and mod images in WebP format')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/${pkgver}.tar.gz")
sha256sums=('5787c17fe3e02d0036a5fddd7bd9b237e7c33ad29a01bd879fa7566ed373ae7f')

_home() {
  export HOME="${srcdir}/home"
  export XDG_CACHE_HOME="${HOME}/.cache"
  export XDG_CONFIG_HOME="${HOME}/.config"
  export XDG_DATA_HOME="${HOME}/.local/share"
}

prepare() {
  cd "nomm-app-${pkgver}"
  sed -i 's|"/app/bin/unrar"|"unrar"|' src/nomm/core/archive_manager.py src/nomm/gui/dashboard.py
  sed -i 's|/app/bin/release_bites.yaml|/usr/share/nomm/release_bites.yaml|' src/nomm/core/tools.py
  sed -i 's|/app/share/|/usr/share/|' src/nomm/core/tools.py src/nomm/gui/application.py
  sed -i 's|"styles/\*.css"|"styles/*.css",\n    "queries/*.graphql"|' pyproject.toml
}

build() {
  cd "nomm-app-${pkgver}"
  export SETUPTOOLS_SCM_PRETEND_VERSION="${pkgver}"
  python -m build --wheel --no-isolation
  rm -rf "${srcdir}/venv"
  python -m venv --system-site-packages --without-pip "${srcdir}/venv"
  "${srcdir}/venv/bin/python" -m installer dist/*.whl
  glib-compile-resources assets/resources.gresource.xml --sourcedir=assets/icons --target=resources.gresource
  for po in locale/*.po; do
    msgfmt "${po}" -o "${po%.po}.mo"
  done
}

check() {
  cd "nomm-app-${pkgver}"
  _home
  "${srcdir}/venv/bin/python" -m pytest -q -p no:cacheprovider
}

package() {
  cd "nomm-app-${pkgver}"
  python -m installer --destdir="${pkgdir}" dist/*.whl
  install -Dm644 release_bites.yaml resources.gresource -t "${pkgdir}/usr/share/nomm"
  cp -r assets "${pkgdir}/usr/share/nomm/"
  install -Dm644 build/flatpak/moe.nomm.Nomm.desktop -t "${pkgdir}/usr/share/applications"
  install -Dm644 build/flatpak/moe.nomm.Nomm.metainfo.xml -t "${pkgdir}/usr/share/metainfo"
  install -Dm644 assets/icons/nomm-logo.svg "${pkgdir}/usr/share/icons/hicolor/scalable/apps/moe.nomm.Nomm.svg"
  for mo in locale/*.mo; do
    lang="${mo##*/}"
    install -Dm644 "${mo}" "${pkgdir}/usr/share/locale/${lang%.mo}/LC_MESSAGES/moe.nomm.Nomm.mo"
  done
}
