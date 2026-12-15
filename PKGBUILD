# Maintainer: Remy Huang <me@remya.top>
pkgname=remya-bar
pkgdesc="A Material Design 3 Expressive desktop bar for Hyprland on Linux"
_app_id=remya_bar
_upstream_ver=0.5.0
pkgver=0.5.0
pkgrel=1
arch=('x86_64')
url="https://github.com/remya-apps/remya-bar"
license=('LicenseRef-PolyForm-Noncommercial-1.0.0')
depends=(
  'remya-core>=0.5.0'
  'gtk3'
  'gtk-layer-shell>=0.6'
  'libcanberra'
  'grim>=1.5'
  'xdg-utils'
  'sqlite'
  'wayland'
  'libxkbcommon'
  'fontconfig'
  'glibc'
  'gcc-libs'
)
optdepends=(
  'hyprland: workspace and window management'
  'wl-clipboard: copy and paste files in the Shelf'
  'codexbar-cli: AI quota rings'
  'nvidia-utils: NVIDIA GPU metrics'
  'inter-font: default display font'
  'ttf-jetbrains-mono: default monospace font'
  'noto-fonts-emoji: default emoji font'
  'noto-fonts-cjk: default CJK fonts'
  'remya-screen-capture: screenshot, recording, color, QR code and text tiles'
  'remya-launcher: clipboard and characters'
)
options=('!strip')

package() {
  cd "${srcdir}/${_srcdir}"

  install -d "${pkgdir}/usr/lib/${_app_id}"
  cp -a build/linux/x64/release/bundle/remya_bar "${pkgdir}/usr/lib/${_app_id}/"
  cp -a build/linux/x64/release/bundle/lib "${pkgdir}/usr/lib/${_app_id}/"
  cp -a build/linux/x64/release/bundle/data "${pkgdir}/usr/lib/${_app_id}/"

  install -d "${pkgdir}/usr/bin"
  ln -s "/usr/lib/${_app_id}/${_app_id}" "${pkgdir}/usr/bin/${_app_id}"

  install -Dm644 "linux/packaging/top.remya.bar.desktop" \
    "${pkgdir}/usr/share/applications/top.remya.bar.desktop"
  install -Dm644 "linux/packaging/remya-bar.json" "${pkgdir}/usr/share/remya/apps/remya-bar.json"
  install -Dm644 "assets/icons/app_icon.svg" \
    "${pkgdir}/usr/share/icons/hicolor/scalable/apps/top.remya.bar.svg"

  install -d "${pkgdir}/usr/lib/systemd/user"
  cat > "${pkgdir}/usr/lib/systemd/user/top.remya.bar.service" << 'EOF'
[Unit]
Description=Remy'a Bar
PartOf=graphical-session.target
After=graphical-session.target
Wants=top.remya.core.service
After=top.remya.core.service

[Service]
ExecStart=/usr/bin/remya_bar
Restart=on-failure
RestartSec=2

[Install]
WantedBy=graphical-session.target
EOF

  install -Dm644 "LICENSE" \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 "assets/licenses/rust-dependencies.txt" \
    "${pkgdir}/usr/share/licenses/${pkgname}/rust-dependencies.txt"
  install -Dm644 "build/linux/x64/release/bundle/share/licenses/virtual-keyboard-unstable-v1.xml" \
    "${pkgdir}/usr/share/licenses/${pkgname}/virtual-keyboard-unstable-v1.xml"
}

_core_ver=0.5.0
makedepends=(
  'clang'
  'cmake'
  'fvm'
  'ninja'
  'python'
  'rustup'
)
conflicts=('remya-bar-bin' 'remya-bar-git')
source=(
  "remya-bar-${_upstream_ver}.tar.gz::${url}/archive/refs/tags/v${_upstream_ver}.tar.gz"
  "remya-core-${_core_ver}.tar.gz::https://github.com/remya-apps/remya-core/archive/refs/tags/v${_core_ver}.tar.gz"
)
sha256sums=('e5a1f3b464bc5c67901b90a11b7e1939166acec5b208e4f8f8f074e0c824daf6'
            '861222435c20b9e54209be003bc8a9dc9702c15d9c76b241e56c0264273c2cd4')
_srcdir="remya-bar"

prepare() {
  ln -sfn "${srcdir}/remya-core-${_core_ver}" "${srcdir}/remya-core"
  ln -sfn "${srcdir}/remya-bar-${_upstream_ver}" "${srcdir}/remya-bar"
}

build() {
  cd "${srcdir}/remya-bar"
  fvm install
  fvm flutter pub get --enforce-lockfile
  fvm flutter build linux --release
}
