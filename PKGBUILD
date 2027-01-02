# Maintainer: Ağyüz <info at agyuz dot com>

pkgbase=foldmesh
pkgname=(foldmesh foldmesh-ui)
pkgver=0.1.0
pkgrel=1
pkgdesc="Keeps folders identical in both directions, on this machine and over SSH"
arch=(x86_64 aarch64)
url="https://github.com/inanagyuz/foldmesh"
license=(GPL-3.0-or-later)
makedepends=(go python-build python-installer python-setuptools python-wheel)
checkdepends=(openssh)
# The program is static: "foldmesh deploy" copies it to other machines.
options=(!debug)
source=("$pkgbase-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('768d5a188214f70e711421052be80ff64e3f5b3a121b0b68853470b6fe9f33a3')

build() {
  cd "$pkgbase-$pkgver"
  export CGO_ENABLED=0 GOFLAGS='-trimpath -mod=readonly -modcacherw'
  go build -ldflags='-s -w' -o foldmesh ./cmd/foldmesh
  packaging/licenses.sh >THIRD_PARTY_LICENSES
  python -m build --wheel --no-isolation ui
}

check() {
  cd "$pkgbase-$pkgver"
  go test ./...
}

package_foldmesh() {
  depends=(openssh)
  optdepends=('foldmesh-ui: window and tray icon')

  cd "$pkgbase-$pkgver"
  install -Dm755 foldmesh -t "$pkgdir/usr/bin"
  install -Dm644 README.md README.tr.md -t "$pkgdir/usr/share/doc/$pkgname"
  install -Dm644 THIRD_PARTY_LICENSES -t "$pkgdir/usr/share/licenses/$pkgname"
}

package_foldmesh-ui() {
  pkgdesc="Window and tray icon of Foldmesh"
  arch=(any)
  depends=("foldmesh=$pkgver-$pkgrel" hicolor-icon-theme pyside6 python qt6-svg)

  cd "$pkgbase-$pkgver/ui"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 data/foldmesh.desktop -t "$pkgdir/usr/share/applications"
  install -Dm644 foldmesh_ui/foldmesh.svg -t "$pkgdir/usr/share/icons/hicolor/scalable/apps"
}
