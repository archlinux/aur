# Maintainer: Zoron <zoronlivingston at gmail.com>

pkgname=mapress
pkgver=0.1.0
pkgrel=1

pkgdesc="A 2D map editor for cartographers"
arch=('x86_64' 'aarch64')
url="https://github.com/fralonra/mapress"
license=('MIT')

depends=(
  'dotnet-runtime>=10'
  'fontconfig'
  'libice'
  'libsm'
  'libx11'
  'mesa'
  'zstd'
)
makedepends=(
  'dotnet-sdk-10.0'
  'rust'
)

_skia_ver=0.153.3
_skia_features=ganesh-gl-jpegd-jpege-pdf-svg-textlayout-x11
_skia_commit=b7f043e0b1e2a850e702
_skia_url="https://github.com/rust-skia/skia-binaries/releases/download/${_skia_ver}"

_skia_binary_x86_64="skia-binaries-${_skia_commit}-x86_64-unknown-linux-gnu-${_skia_features}.tar.gz"
_skia_binary_aarch64="skia-binaries-${_skia_commit}-aarch64-unknown-linux-gnu-${_skia_features}.tar.gz"

source=("https://github.com/fralonra/$pkgname/archive/v${pkgver}-aur.1.tar.gz")
source_x86_64=("${_skia_binary_x86_64}::${_skia_url}/${_skia_binary_x86_64}")
source_aarch64=("${_skia_binary_aarch64}::${_skia_url}/${_skia_binary_aarch64}")

sha256sums=('9075ae1765d0e324807d4ab708616b7d1f1df38beb2cac81fa94eb6c0c327bfa')
sha256sums_x86_64=('5f26f871eaf2596d6ee224b264041ce914f2676b66b08bc1b73ca5c22274bd1b')
sha256sums_aarch64=('670540e2b7ef0cad24b0c423b07017e8842ca1826e1f9d08c94b42e5006f7826')

noextract=(
  "$_skia_binary_x86_64"
  "$_skia_binary_aarch64"
)

prepare() {
  local skia_binary
  case "$CARCH" in
    x86_64)  skia_binary=$_skia_binary_x86_64 ;;
    aarch64) skia_binary=$_skia_binary_aarch64 ;;
  esac
  export SKIA_BINARIES_URL="file://${srcdir}/${skia_binary}"

  export DOTNET_CLI_TELEMETRY_OPTOUT=1 DOTNET_NOLOGO=1
  export ZSTD_SYS_USE_PKG_CONFIG=1
}

build() {
  cd "$srcdir/$pkgname-$pkgver-aur.1"

  cargo install just
  cargo install uniffi-bindgen-cs --git https://github.com/NordSecurity/uniffi-bindgen-cs --tag v0.12.1+v0.32.2
  just --justfile "backend/justfile" \
    --working-directory backend \
    build
  
  local rid
  case "$CARCH" in
    x86_64)  rid=linux-x64 ;;
    aarch64) rid=linux-arm64 ;;
  esac
  dotnet publish src/Mapress/Mapress.csproj \
    -c Release \
    -r "$rid" \
    --no-self-contained \
    -o "publish"
}

package() {
  cd "$srcdir/$pkgname-$pkgver-aur.1"

  mkdir -p $pkgdir/opt/mapress/ $pkgdir/usr/bin
  cp -a publish/* $pkgdir/opt/mapress/
  ln -s $pkgdir/opt/mapress/mapress              $pkgdir/usr/bin/mapress

  install -Dm644 packaging/linux/mapress.desktop $pkgdir/usr/share/applications/io.github.fralonra.mapress.desktop
  install -Dm644 packaging/mapress.svg           $pkgdir/usr/share/icons/hicolor/scalable/apps/io.github.fralonra.mapress.svg
}
