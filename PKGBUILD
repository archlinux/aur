# Maintainer: Umar Alfarouk <medrivia@gmail.com>

pkgname=zfontmanager
pkgver=0.21.1
pkgrel=1
pkgdesc='Cross-platform font manager: live previews, activation toggles, tags and one-click install'
arch=('x86_64' 'aarch64')
url='https://github.com/TheHolyOneZ/ZFontManager'
license=('GPL-3.0-only')
depends=('alsa-lib' 'dbus' 'gtk3' 'libayatana-appindicator' 'libgcc' 'webkit2gtk-4.1')
makedepends=('cargo' 'nodejs' 'pnpm')
options=('!debug')
source=("$pkgname-$pkgver.tar.gz::https://github.com/TheHolyOneZ/ZFontManager/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('e6f1e918c0b269a37db1738fc55ebcfbe4af2392c3919ea8ff61919d2e563b88')

_srcname="ZFontManager-$pkgver"

prepare() {
  cd "$_srcname"
  export CARGO_HOME="$srcdir/cargo-home"
  pnpm install --frozen-lockfile
}

build() {
  cd "$_srcname"
  export CARGO_HOME="$srcdir/cargo-home"
  # Serial codegen keeps rustc's peak memory low enough for ~6 GB machines.
  export CARGO_PROFILE_RELEASE_CODEGEN_UNITS=1
  # Avoid any rustc wrapper the user may have configured globally.
  export CARGO_BUILD_RUSTC_WRAPPER=""
  # As with other Rust packages: makepkg.conf's RUSTFLAGS and -flto=auto
  # (inherited via CFLAGS/CXXFLAGS/LDFLAGS) can break the link of vendored
  # static native libraries. Drop both.
  unset RUSTFLAGS
  export CFLAGS="${CFLAGS//-flto=auto/}"
  export CXXFLAGS="${CXXFLAGS//-flto=auto/}"
  export LDFLAGS="${LDFLAGS//-flto=auto/}"
  # beforeBuildCommand runs the tsc/vite frontend build; --no-bundle skips
  # AppImage/deb/rpm generation, we install the files ourselves.
  pnpm exec tauri build --no-bundle
}

package() {
  cd "$_srcname"
  install -Dm755 src-tauri/target/release/zfontmanager "$pkgdir/usr/bin/zfontmanager"
  install -Dm644 src-tauri/icons/32x32.png "$pkgdir/usr/share/icons/hicolor/32x32/apps/zfontmanager.png"
  install -Dm644 src-tauri/icons/128x128.png "$pkgdir/usr/share/icons/hicolor/128x128/apps/zfontmanager.png"
  install -Dm644 src-tauri/icons/128x128@2x.png "$pkgdir/usr/share/icons/hicolor/256x256/apps/zfontmanager.png"
  install -Dm644 src-tauri/icons/icon.png "$pkgdir/usr/share/icons/hicolor/512x512/apps/zfontmanager.png"
  # Same content as upstream's deb.
  cat > zfontmanager.desktop <<EOF
[Desktop Entry]
Categories=Utility;
Comment=The free, open-source font manager for Linux, Windows and macOS.
Exec=zfontmanager
StartupWMClass=zfontmanager
Icon=zfontmanager
Name=ZFontManager
Terminal=false
Type=Application
EOF
  install -Dm644 zfontmanager.desktop "$pkgdir/usr/share/applications/zfontmanager.desktop"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
