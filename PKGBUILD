# Maintainer: jaboll <spexe0011@gmail.com>
# Maintainer: HurricanePootis <hurricanepootis@protonmail.com>

pkgname=open-quickshare
pkgver=0.19.0
pkgrel=1
pkgdesc="Complete Quick Share implementation for Linux with Bluetooth LE and Wi-Fi Direct"
arch=('x86_64' 'aarch64')
url="https://github.com/ignotusbucius/${pkgname}"
license=('GPL-3.0-only')

depends=(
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

provides=(
  'r-quick-share'
  'rquickshare'
)

options=('!lto')

source=("${pkgname}-${pkgver}.tar.gz::$url/archive/refs/tags/v${pkgver}.tar.gz")

sha256sums=('27d3c5eeb1a7eb6a1c5b3ff2639c61ee7f7a806c3a3c136e2b4292122118818d')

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
  pnpm tauri build -b deb
}

package() {
  cd "${pkgname}-$pkgver/app/main"
  cp -a src-tauri/target/release/bundle/deb/${pkgname}_${pkgver}_*/data/* "${pkgdir}"
  # Application desktop file name, binary name, and icons needs to match to get working icons on Wayland. This means this project no longer conflicts with rquickshare. This
  mv "${pkgdir}/usr/bin/rquickshare" "${pkgdir}/usr/bin/open-quickshare"
  cd "${pkgdir}/usr/share/icons/hicolor"
  for _size in {32,128,256}
  do
	  _size2=${_size}
	  [[ "256" = "${_size}" ]] && _size2="${_size}@2"
	  mv ${_size}x${_size2}/apps/rquickshare.png ${_size}x${_size2}/apps/open-quickshare.png
  done
  sed -i 's/rquickshare/open-quickshare/g' "$pkgdir/usr/share/applications/${pkgname}.desktop"
}
