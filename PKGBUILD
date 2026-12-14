# Maintainer: Remy Huang <me@remya.top>
pkgname=remya-bar-git
pkgdesc="A Material Design 3 Expressive desktop bar for Hyprland on Linux (git)"
_app_id=remya_bar
_upstream_ver=0.5.0-dev.20261214.0
pkgver=0.5.0_dev.20261214.0.r250.gafcd835
pkgrel=1
arch=('x86_64')
url="https://github.com/remya-apps/remya-bar"
license=('LicenseRef-PolyForm-Noncommercial-1.0.0')
depends=(
  'remya-core>=0.5.0_dev.20261214.0'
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

_core_ver=0.5.0-dev.20261214.0
makedepends=(
  'clang'
  'cmake'
  'fvm'
  'git'
  'ninja'
  'python'
  'rustup'
)
provides=('remya-bar')
conflicts=('remya-bar' 'remya-bar-bin')
source=(
  "git+${url}.git"
  "git+https://github.com/remya-apps/remya-core.git#tag=v${_core_ver}"
)
sha256sums=('SKIP' 'SKIP')
_srcdir="remya-bar"

pkgver() {
  cd "${srcdir}/remya-bar"
  local ver
  ver=$(sed -n 's/^version:[[:space:]]*//p' pubspec.yaml | head -n1 | tr '-' '_')
  printf "%s.r%s.g%s" "${ver}" "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

build() {
  cd "${srcdir}/remya-bar"
  fvm install
  fvm flutter pub get --enforce-lockfile
  fvm flutter build linux --release
}
