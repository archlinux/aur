# Maintainer: jaboll <spexe0011@gmail.com>
# Maintainer: HurricanePootis <hurricanepootis@protonmail.com>

pkgname=open-quickshare
pkgver=0.21.0
pkgrel=1
pkgdesc="Complete Quick Share implementation for Linux with Bluetooth LE and Wi-Fi Direct"
arch=('x86_64' 'aarch64')
url="https://github.com/ignotusbucius/${pkgname}"
license=('GPL-3.0-only')

depends=(
  'bash'
  'gtk3'
  'cairo'
  'glib2'
  'hicolor-icon-theme'
  'libgcc'
  'dbus'
  'glibc'
  'gdk-pixbuf2'
  'libsoup3'
  'webkit2gtk-4.1'
  'bluez'
  'networkmanager'
)

optdepends=(
  'wpa_supplicant: Wi-Fi Direct support with a compatible NetworkManager backend'
  'bluez-utils: Bluetooth troubleshooting utilities'
)

makedepends=(
  'cargo'
  'nodejs'
  'pnpm'
  'protobuf'
)

provides=('r-quick-share')
conflicts=('r-quick-share')

options=('!lto')

source=("${pkgname}-${pkgver}.tar.gz::$url/archive/refs/tags/v${pkgver}.tar.gz")

sha256sums=('ca0a5629cc886afb7e19c9e8205845f49ab279dabf4960349887b7e478f26bd3')

prepare() {
  cd "${pkgname}-$pkgver/app/main"
  export RUSTUP_TOOLCHAIN=stable
  #Don't write files to home directory
  pnpm c --location project set store-dir "${srcdir}/pnpm-store"
  pnpm c --location project set cacheDir "${srcdir}/pnpm-cache"
  pnpm install --frozen-lockfile
}

build() {
  cd "${pkgname}-$pkgver/app/main"
  export RUSTUP_TOOLCHAIN=stable
  pnpm tauri build -b deb --config '{"mainBinaryName":"open-quickshare"}'
}

package() {
  cd "${pkgname}-$pkgver/app/main"
  cp -a src-tauri/target/release/bundle/deb/${pkgname}_${pkgver}_*/data/* "${pkgdir}"
}
