# Maintainer: agony <27015 at riseup dot net>

pkgname=voyager
pkgver=2.49.1
pkgrel=1
pkgdesc='Mobile-first client for Lemmy and PieFed'
arch=('x86_64' 'aarch64')
url='https://github.com/aeharding/voyager'
license=('AGPL-3.0-only AND CC0-1.0')
depends=('cairo' 'dbus' 'gdk-pixbuf2' 'glib2' 'glibc' 'gtk3' 'hicolor-icon-theme' 'libgcc' 'libsoup3' 'webkit2gtk-4.1')
optdepends=('gst-plugins-good: audio and video playback')
makedepends=('cargo' 'nodejs' 'pnpm')
options=('!lto')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/${pkgver}.tar.gz")
sha256sums=('7f2da008ca5fdc4f1310a5f3d894f24f1a0cb34f3b69bcf65a78c54a77c9bf6d')

_env() {
  export HOME="${srcdir}/home"
  export XDG_CONFIG_HOME="${HOME}/.config"
  export XDG_DATA_HOME="${HOME}/.local/share"
  export XDG_CACHE_HOME="${HOME}/.cache"
  export pnpm_config_store_dir="${srcdir}/pnpm-store"
  export pnpm_config_manage_package_manager_versions=false
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  mkdir -p "${HOME}"
}

prepare() {
  cd "${pkgname}-${pkgver}"
  _env
  pnpm install --frozen-lockfile
  cd src-tauri
  cargo fetch --locked --target host-tuple
}

build() {
  cd "${pkgname}-${pkgver}"
  _env
  TAURI_ENV_PLATFORM=linux pnpm build
  cd src-tauri
  export RUSTFLAGS="${RUSTFLAGS} --remap-path-prefix=${srcdir}=/usr/src/debug/${pkgbase}"
  cargo build --frozen --release --features tauri/custom-protocol
}

check() {
  cd "${pkgname}-${pkgver}"
  _env
  TZ=UTC pnpm exec vitest run --reporter=dot < /dev/null
}

package() {
  cd "${pkgname}-${pkgver}"
  install -Dm755 src-tauri/target/release/voyager -t "${pkgdir}/usr/bin"
  install -Dm644 flatpak/app.vger.voyager.desktop -t "${pkgdir}/usr/share/applications"
  install -Dm644 flatpak/app.vger.voyager.metainfo.xml -t "${pkgdir}/usr/share/metainfo"
  for size in 32 64 128; do
    install -Dm644 "src-tauri/icons/${size}x${size}.png" \
      "${pkgdir}/usr/share/icons/hicolor/${size}x${size}/apps/app.vger.voyager.png"
  done
  install -Dm644 src-tauri/icons/128x128@2x.png "${pkgdir}/usr/share/icons/hicolor/256x256/apps/app.vger.voyager.png"
  install -Dm644 src-tauri/icons/icon.png "${pkgdir}/usr/share/icons/hicolor/512x512/apps/app.vger.voyager.png"
}
