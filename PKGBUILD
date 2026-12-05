# Maintainer: Miyu <miyu at miyuushi dot space>
# SPDX-License-Identifier: 0BSD

pkgname=qocr-git
pkgver=r52.f90e210
pkgrel=1
pkgdesc='Japanese OCR overlay for Wayland with Yomitan integration'
arch=('x86_64')
url='https://github.com/miyuushi/qocr'
license=('GPL-3.0-only')
depends=('python' 'python-pillow' 'python-protobuf>=6.32.1' 'qt6-webchannel'
         'qt6-webengine' 'quickshell-qocr' 'slurp' 'wl-clipboard')
makedepends=('git' 'python-build' 'python-installer' 'python-setuptools' 'python-wheel')
optdepends=('grim: screenshot backend for screencopy compositors'
            'spectacle: screenshot backend for KDE Plasma Wayland (requires --scaled)')
provides=('qocr')
conflicts=('qocr')
source=("qocr::git+$url#branch=main")
sha256sums=('SKIP')

pkgver() {
  cd qocr
  printf 'r%s.%s' "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

build() {
  cd qocr
  python -m build --wheel --no-isolation
}

check() {
  cd qocr
  PYTHONPATH=src python -m unittest discover -s tests -v
}

package() {
  cd qocr
  python -m installer --destdir="$pkgdir" dist/*.whl

  install -Dm644 shell.qml "$pkgdir/usr/share/qocr/shell.qml"
  install -Dm644 -t "$pkgdir/usr/share/qocr/shell" shell/*.qml shell/*.qsb
  install -Dm644 README.md "$pkgdir/usr/share/doc/qocr/README.md"

  cat > "$pkgdir/usr/bin/qocr" <<'EOF'
#!/bin/sh
exec "${QOCR_QUICKSHELL:-/usr/bin/quickshell}" -p /usr/share/qocr "$@"
EOF
  chmod 755 "$pkgdir/usr/bin/qocr"
}
