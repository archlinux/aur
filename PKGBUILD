# Maintainer: Amogus <amogussugomus@proton.me>

pkgname=formfabric
pkgver=0.71.0
pkgrel=1
pkgdesc="Garment pattern design and cloth simulation application"
arch=('x86_64')
url="https://github.com/nodemode-dev/formfabric"
license=('Apache-2.0')
depends=(
  'cairo'
  'dbus'
  'gdk-pixbuf2'
  'glib2'
  'gtk3'
  'libsoup3'
  'webkit2gtk-4.1'
)
makedepends=(
  'nodejs'
  'npm'
  'python'
  'rust'
  'webkit2gtk-4.1'
)
source=(
  "$pkgname-$pkgver.tar.gz::https://github.com/nodemode-dev/formfabric/archive/refs/tags/v$pkgver.tar.gz"
  "form3d-0.17.2.tar::https://github.com/nodemode-dev/formai-binaries/releases/download/form3d-0.17.2/form3d-0.17.2.tar"
)
noextract=('form3d-0.17.2.tar')
sha256sums=(
  '46d5db63beabb6b2118ec719dece6191ccd5f800416119152f18cff1cec8a161'
  '143cfb0e88263157c78c363409414ddac621375348b1849ee86c0d97c8324aee'
)

build() {
  cd "$srcdir/$pkgname-$pkgver"

  export FORM3D_ARCHIVE="$srcdir/form3d-0.17.2.tar"

  python3 -m venv backend/venv
  backend/venv/bin/python -m pip install --no-cache-dir --upgrade pip
  backend/venv/bin/python -m pip install --no-cache-dir \
    -r backend/requirements.txt \
    -r backend/requirements_desktop.txt

  ( cd frontend && npm ci --no-audit --no-fund )

  ./setup/engine_build
  ./setup/engine_wasm
  ./setup/build_frontend
  ./setup/freeze_backend

  ./frontend/node_modules/.bin/tauri build --bundles deb
}

check() {
  cd "$srcdir/$pkgname-$pkgver"

  python3 setup/version.py check
  local engine
  engine="$(find src-tauri/binaries -maxdepth 1 -type f -name 'formfabric-engine-*' -print -quit)"
  "$engine" --selfcheck
}

package() {
  cd "$srcdir/$pkgname-$pkgver"

  local deb data
  deb="$(find src-tauri/target/release/bundle/deb -maxdepth 1 -type f -name '*.deb' -print -quit)"
  data="$(ar t "$deb" | grep '^data\.tar')"
  ar p "$deb" "$data" | bsdtar -xf - -C "$pkgdir"

  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 NOTICE.md "$pkgdir/usr/share/licenses/$pkgname/NOTICE.md"
  install -Dm644 THIRD-PARTY-NOTICES.txt "$pkgdir/usr/share/licenses/$pkgname/THIRD-PARTY-NOTICES.txt"
}
