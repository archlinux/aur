# Maintainer: Fermín Olaiz <fermin@olaiz.net>
# Maintainer: artemp841 (doesn't have an AUR account yet)

pkgbase=emojilla
pkgname=('emojilla' 'emojilla-fcitx5' 'emojilla-ibus')
pkgver=0.9.0
pkgrel=1
_twemoji_ver=17.0.3
pkgdesc='Fast GTK4 emoji picker for Linux'
arch=('x86_64' 'aarch64')
url='https://gitlab.com/artemp841/emojilla'
license=('MIT' 'CC-BY-4.0')
depends=('gtk4' 'zstd')
makedepends=('cargo' 'pkgconf' 'cmake' 'fcitx5' 'ibus')
optdepends=(
  'noto-fonts-emoji: fallback system emoji font'
  'xdotool: X11 only: types the emoji into the focused window (libxdo); without it the emoji is copied to the clipboard'
  'libxi: X11 only: keyboard grab while the picker is open (already pulled in by gtk4)'
  'wtype: Wayland only (sway, Hyprland, labwc, niri): types the emoji when no input-method shim is installed; not needed on X11'
  'emojilla-fcitx5: Wayland direct insertion through Fcitx5 (KDE, Xfce, Chromium/Electron); not needed on X11'
  'emojilla-ibus: Wayland direct insertion through IBus (GNOME, Ubuntu; experimental); not needed on X11'
  'libnotify: desktop notifications (notify-send)'
)
source=(
  "${pkgbase}-${pkgver}.tar.gz::${url}/-/archive/v${pkgver}/${pkgbase}-v${pkgver}.tar.gz"
  "twemoji-${_twemoji_ver}.tar.gz::https://github.com/jdecked/twemoji/archive/refs/tags/v${_twemoji_ver}.tar.gz"
)
sha256sums=(
  'fad88136f15b55eea1c5c914d035746784d70b0599810f984eb1087e8ba287b7'
  'a0855654b633045ae2337537e77f1bb4361162f7fcd910e613eaab1d6d9c5fca'
)

prepare() {
  cd "${srcdir}/${pkgbase}-v${pkgver}"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "${srcdir}/${pkgbase}-v${pkgver}"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  # Link the system libzstd (the `zstd` dependency) instead of zstd-sys's bundled copy.
  export ZSTD_SYS_USE_PKG_CONFIG=1
  # Keep the builder's home and build directories out of the binaries (panic messages embed paths).
  RUSTFLAGS+=" --remap-path-prefix=${CARGO_HOME:-$HOME/.cargo}=/cargo --remap-path-prefix=${srcdir}=/src"
  export RUSTFLAGS
  cargo build --release --frozen -p emojilla -p emojilla-ibus
  cargo build --release --frozen -p emojilla-assets --bin pack_twemoji
  cmake -S integrations/fcitx5 -B build-fcitx5 -DCMAKE_BUILD_TYPE=Release -DCMAKE_INSTALL_PREFIX=/usr
  cmake --build build-fcitx5
  target/release/pack_twemoji \
    "${srcdir}/twemoji-${_twemoji_ver}/assets/svg" \
    "twemoji-${_twemoji_ver}.epka"
}

check() {
  cd "${srcdir}/${pkgbase}-v${pkgver}"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  export ZSTD_SYS_USE_PKG_CONFIG=1
  cargo test --frozen -p emojilla-core -p emojilla -p emojilla-ibus --bins
}

package_emojilla() {
  pkgdesc='Fast GTK4 emoji picker for Linux'
  depends=('gtk4' 'zstd')
  install=emojilla.install
  cd "${srcdir}/${pkgbase}-v${pkgver}"
  install -Dm755 target/release/emojilla "${pkgdir}/usr/bin/emojilla"
  install -Dm644 "twemoji-${_twemoji_ver}.epka" \
    "${pkgdir}/usr/share/emojilla/twemoji-${_twemoji_ver}.epka"
  install -Dm644 packaging/emojilla.desktop \
    "${pkgdir}/usr/share/applications/emojilla.desktop"
  install -Dm644 packaging/emojilla.service \
    "${pkgdir}/usr/lib/systemd/user/emojilla.service"
  install -Dm644 assets/icons/emojilla.svg "${pkgdir}/usr/share/icons/hicolor/scalable/apps/emojilla.svg"
  install -Dm644 packaging/emojilla.1 "${pkgdir}/usr/share/man/man1/emojilla.1"
  install -Dm644 README.adoc "${pkgdir}/usr/share/doc/${pkgname}/README.adoc"
  install -Dm644 docs/INSTALLATION.adoc docs/CONFIGURATION.adoc -t "${pkgdir}/usr/share/doc/${pkgname}/docs"
  install -Dm644 docs/screenshot-dark.png docs/screenshot-light.png -t "${pkgdir}/usr/share/doc/${pkgname}/docs"
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 assets/emojibase/LICENSE \
    "${pkgdir}/usr/share/licenses/${pkgname}/emojibase-LICENSE"
  install -Dm644 assets/twemoji/LICENSE \
    "${pkgdir}/usr/share/licenses/${pkgname}/twemoji-LICENSE"
  install -Dm644 assets/twemoji/LICENSE-GRAPHICS \
    "${pkgdir}/usr/share/licenses/${pkgname}/twemoji-LICENSE-GRAPHICS"
}

package_emojilla-fcitx5() {
  pkgdesc='Fcitx5 addon for emojilla: Wayland direct insertion through Fcitx5 (KDE, Xfce, Chromium/Electron); not needed on X11'
  install=emojilla-fcitx5.install
  optdepends=()
  depends=('emojilla' 'fcitx5')
  license=('MIT')
  cd "${srcdir}/${pkgbase}-v${pkgver}"
  DESTDIR="${pkgdir}" cmake --install build-fcitx5
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}

package_emojilla-ibus() {
  pkgdesc='IBus shim for emojilla: Wayland direct insertion through IBus (GNOME, Ubuntu; experimental); not needed on X11'
  install=emojilla-ibus.install
  optdepends=()
  depends=('emojilla' 'ibus')
  license=('MIT')
  cd "${srcdir}/${pkgbase}-v${pkgver}"
  install -Dm755 target/release/emojilla-ibus "${pkgdir}/usr/bin/emojilla-ibus"
  install -Dm644 packaging/ibus/emojilla-ibus.desktop \
    "${pkgdir}/etc/xdg/autostart/emojilla-ibus.desktop"
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
