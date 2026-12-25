# Maintainer: xxnuo <alexcheery5@gmail.com>

pkgname=lfc-git
pkgver=0.9.7.2.r0.g7e1e94f
pkgrel=1
_flutter=3.50.3
_rust_toolchain=1.100.0
_lzc_bridge_tag=lzc-bridge-be6dc90
_ca_bundle=cacert-2026-09-25.pem
pkgdesc='A multi-platform proxy client based on the Concord core with LazyCat network support (git version)'
arch=('x86_64' 'aarch64')
url='https://github.com/xxnuo/FlClash'
license=('GPL-3.0-or-later')
provides=('lfc')
conflicts=('lfc')
depends=(
  'at-spi2-core'
  'cairo'
  'fontconfig'
  'gdk-pixbuf2'
  'glib2'
  'glibc'
  'gtk3'
  'hicolor-icon-theme'
  'libepoxy'
  'libgcc'
  'libstdc++'
  'libx11'
  'pango'
  'wayland'
)
makedepends=(
  'clang'
  'cmake'
  'fvm'
  'git'
  'go'
  'ninja'
  'patchelf'
  'rustup'
)
optdepends=(
  'polkit: for installing the privileged TUN helper service'
)
options=('!strip' '!debug' '!lto')
install=lfc.install
source=(
  "lfc::git+${url}.git#branch=lzc"
  'git+https://github.com/chen08209/prism_ui.git'
  'git+https://github.com/xxnuo/concord.git'
  "https://curl.se/ca/${_ca_bundle}"
  'com.lfc.desktop'
)
source_x86_64=(
  "lzc-bridge-linux-x64.tar.gz::${url}/releases/download/${_lzc_bridge_tag}/lzc-bridge-linux-x64.tar.gz"
)
source_aarch64=(
  "lzc-bridge-linux-arm64.tar.gz::${url}/releases/download/${_lzc_bridge_tag}/lzc-bridge-linux-arm64.tar.gz"
)
noextract=(
  'lzc-bridge-linux-x64.tar.gz'
  'lzc-bridge-linux-arm64.tar.gz'
)
sha256sums=(
  'SKIP'
  'SKIP'
  'SKIP'
  'a41b5d356aea97a529fe27e0f7316d2f9d946d75927476cf9cf1b90637d00505'
  '2c37ce0080050706f59a05f8033f8f048987ebbb16579cb199e896e4ab86ea01'
)
sha256sums_x86_64=(
  '3d07f4aebc3e8bc7056b31696e7b6869466ee9bf038720f91664dbefbbe68676'
)
sha256sums_aarch64=(
  'b42d678468308ae18ecff80b931dea23eb51fa14caba38382186ac1dacb38bbd'
)

_flutter_arch() {
  case "${CARCH}" in
    aarch64) echo 'arm64' ;;
    *) echo 'x64' ;;
  esac
}

pkgver() {
  cd "${srcdir}/lfc"
  git describe --long --tags --abbrev=7 | sed 's/^v//;s/-\([0-9]*\)-g/.r\1.g/;s/-/./g'
}

prepare() {
  cd "${srcdir}/lfc"
  git submodule init
  git config submodule.plugins/prism_ui.url "${srcdir}/prism_ui"
  git config submodule.concord.url "${srcdir}/concord"
  git -c protocol.file.allow=always submodule update

  install -Dm644 "${srcdir}/${_ca_bundle}" concord/assets/ca-certificates.crt

  local _arch
  _arch="$(_flutter_arch)"
  rm -rf .tmp/lzc-bridge/dist
  mkdir -p .tmp/lzc-bridge/dist
  tar -xzf "${srcdir}/lzc-bridge-linux-${_arch}.tar.gz" -C .tmp/lzc-bridge/dist

  sed -i 's|-Werror|-Wno-error|' linux/CMakeLists.txt
  sed -i "s|go1.27.3|$(go version | awk '{ print $3 }')|" concord/crates/tsnet/go/go.mod

  fvm install "${_flutter}" --skip-pub-get
  fvm use "${_flutter}" --force --skip-pub-get
  fvm flutter --disable-analytics
}

build() {
  cd "${srcdir}/lfc"
  rustup toolchain install "${_rust_toolchain}" --profile minimal
  export RUSTUP_TOOLCHAIN="${_rust_toolchain}"

  fvm flutter pub get
  fvm flutter build linux --release --dart-define APP_ENV=stable

  local _arch _bundle
  _arch="$(_flutter_arch)"
  _bundle="build/linux/${_arch}/release/bundle"
  for _so in "${_bundle}"/lib/*.so; do
    [ -f "${_so}" ] || continue
    patchelf --set-rpath '$ORIGIN' "${_so}"
  done
}

package() {
  cd "${srcdir}/lfc"
  local _arch _bundle
  _arch="$(_flutter_arch)"
  _bundle="build/linux/${_arch}/release/bundle"

  install -dm755 "${pkgdir}/usr/lib/lfc" "${pkgdir}/usr/bin"
  cp -a "${_bundle}/." "${pkgdir}/usr/lib/lfc/"
  chmod -R u=rwX,go=rX "${pkgdir}/usr/lib/lfc"
  ln -s /usr/lib/lfc/lfc "${pkgdir}/usr/bin/lfc"

  install -Dm644 "${srcdir}/com.lfc.desktop" "${pkgdir}/usr/share/applications/com.lfc.desktop"
  install -Dm644 assets/images/icon.png "${pkgdir}/usr/share/icons/hicolor/256x256/apps/lfc.png"
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
