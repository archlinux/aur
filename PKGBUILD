# Maintainer: Remy Huang <me@remya.top>
pkgname=remya-bar-bin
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

provides=("remya-bar=${pkgver}")
conflicts=('remya-bar' 'remya-bar-git')
source=("${_app_id}-${_upstream_ver}-linux-x86_64.tar.zst::${url}/releases/download/v${_upstream_ver}/${_app_id}-${_upstream_ver}-linux-x86_64.tar.zst")
sha256sums=('e3e9a4d8dbea28491b5cbacb103c5e254e858652e17097fd1883e79b14facd93')
_srcdir="${_app_id}-${_upstream_ver}-linux-x86_64"
