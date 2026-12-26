# Maintainer: Mark Wagie <mark dot wagie at proton dot me>
pkgname=protonup-qt
_app_id=net.davidotek.pupgui2
pkgver=2.16.0
pkgrel=2
pkgdesc="Install and manage GE-Proton, Luxtorpeda & more for Steam, Lutris and Heroic"
arch=('any')
url="https://davidotek.github.io/protonup-qt"
license=('GPL-3.0-or-later')
depends=(
  'pyside6'
  'python-inputs'
  'python-pyxdg'
  'python-requests'
  'python-steam'
  'python-vdf'
  'python-yaml'
  'python-zstandard'
  'qt6-tools'
  'which'
)
makedepends=(
  'git'
  'python-build'
  'python-installer'
  'python-setuptools'
  'python-wheel'
)
checkdepends=(
  'appstream'
  'desktop-file-utils'
)
optdepends=(
  'dosbox: required for Boxtron'
  'inotify-tools: required for Boxtron & Roberta'
  'scummvm: required for Roberta'
  'timidity++: required for Boxtron'
)
source=("git+https://github.com/DavidoTek/ProtonUp-Qt.git#tag=v$pkgver"
        'https://github.com/DavidoTek/ProtonUp-Qt/pull/681.patch')
sha256sums=('2f4a2d8e7ca6033d7c28978369e657f47dc95fe80f0da67002142711ad0b9957'
            'f4083095733e571819761bae9f13ed0c736ab9c33df473fe91edf6ad1c13b8e0')

prepare() {
  cd ProtonUp-Qt
  git clean -dfx

  # Fix Steam game list is empty
  # https://github.com/DavidoTek/ProtonUp-Qt/issues/673
  git apply -3 ../681.patch
}

build() {
  cd ProtonUp-Qt
  python -m build --wheel --no-isolation
}

check() {
  cd ProtonUp-Qt
  appstreamcli validate --no-net "share/metainfo/${_app_id}.appdata.xml"
  desktop-file-validate "share/applications/${_app_id}.desktop"
}

package() {
  cd ProtonUp-Qt
  python -m installer --destdir="$pkgdir" dist/*.whl

  cp -a share "$pkgdir/usr/"

  ln -s "/usr/bin/$pkgname" "$pkgdir/usr/bin/${_app_id}"
}
