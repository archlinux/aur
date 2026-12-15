# Maintainer: Remy Huang <me@remya.top>
pkgname=remya-launcher
pkgdesc="Application launcher and clipboard history for Hyprland"
_app_id=remya_launcher
_upstream_ver=0.3.0
pkgver=0.3.0
pkgrel=1
arch=('x86_64')
url="https://github.com/remya-apps/remya-launcher"
license=('LicenseRef-PolyForm-Noncommercial-1.0.0')
depends=(
  'remya-core>=0.5.0'
  'gtk3'
  'gtk-layer-shell>=0.6'
  'fontconfig'
  'ripgrep'
  'xdg-utils'
  'wl-clipboard'
  'wayland'
  'libxkbcommon'
  'glibc'
  'gcc-libs'
)
optdepends=(
  'flatpak: install Flatpak applications'
  'sudo: install official repository packages with pacman'
  'paru: search and install AUR packages with paru'
  'yay: search and install AUR packages with yay'
  'hyprland: paste into the active window and open results on the current workspace'
  'git: filter file searches by Git changes'
  'inter-font: default display font'
  'ttf-jetbrains-mono: default monospace font'
  'noto-fonts-emoji: default emoji font'
  'noto-fonts-cjk: default CJK fonts'
)
options=('!strip')

package() {
  cd "${srcdir}/${_srcdir}"

  install -d "${pkgdir}/usr/lib/${_app_id}"
  cp -a build/linux/x64/release/bundle/remya-launcher-{clipboard,calculator,apps,web,files} "${pkgdir}/usr/lib/${_app_id}/"
  cp -a build/linux/x64/release/bundle/remya_launcher "${pkgdir}/usr/lib/${_app_id}/"
  cp -a build/linux/x64/release/bundle/lib "${pkgdir}/usr/lib/${_app_id}/"
  cp -a build/linux/x64/release/bundle/data "${pkgdir}/usr/lib/${_app_id}/"

  install -d "${pkgdir}/usr/bin"
  ln -s "/usr/lib/${_app_id}/${_app_id}" "${pkgdir}/usr/bin/${_app_id}"

  install -Dm644 "linux/packaging/top.remya.launcher.desktop" \
    "${pkgdir}/usr/share/applications/top.remya.launcher.desktop"
  install -Dm644 "linux/packaging/remya-launcher.json" "${pkgdir}/usr/share/remya/apps/remya-launcher.json"
  install -Dm644 "assets/icons/app_icon.svg" \
    "${pkgdir}/usr/share/icons/hicolor/scalable/apps/top.remya.launcher.svg"

  install -d "${pkgdir}/usr/lib/systemd/user"
  cat > "${pkgdir}/usr/lib/systemd/user/top.remya.launcher.clipboard.service" << 'EOF'
[Unit]
Description=Remya Launcher clipboard history
PartOf=graphical-session.target
After=graphical-session.target
Wants=top.remya.core.service
After=top.remya.core.service

[Service]
ExecStart=/usr/lib/remya_launcher/remya-launcher-clipboard
Restart=on-failure
RestartSec=2
UMask=0077
LimitCORE=0

[Install]
WantedBy=graphical-session.target
EOF

  cat > "${pkgdir}/usr/lib/systemd/user/top.remya.launcher.apps.service" << 'EOF'
[Unit]
Description=Remya Launcher apps index
PartOf=graphical-session.target
After=graphical-session.target

[Service]
ExecStart=/usr/lib/remya_launcher/remya-launcher-apps --daemon
KillMode=process
Restart=on-failure
RestartSec=2
UMask=0077
LimitCORE=0

[Install]
WantedBy=graphical-session.target
EOF

  install -Dm644 "LICENSE" \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 "build/linux/x64/release/bundle/data/licenses/rust-notices.txt" \
    "${pkgdir}/usr/share/licenses/${pkgname}/rust-dependencies.txt"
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
conflicts=('remya-launcher-bin' 'remya-launcher-git')
source=(
  "remya-launcher-${_upstream_ver}.tar.gz::${url}/archive/refs/tags/v${_upstream_ver}.tar.gz"
  "remya-core-${_core_ver}.tar.gz::https://github.com/remya-apps/remya-core/archive/refs/tags/v${_core_ver}.tar.gz"
)
sha256sums=('ed8b21757c0aca8f5b8f6fb3ffda208d9e7915200c145731f270e976aecc9147'
            '861222435c20b9e54209be003bc8a9dc9702c15d9c76b241e56c0264273c2cd4')
_srcdir="remya-launcher"

prepare() {
  ln -sfn "${srcdir}/remya-core-${_core_ver}" "${srcdir}/remya-core"
  ln -sfn "${srcdir}/remya-launcher-${_upstream_ver}" "${srcdir}/remya-launcher"
}

build() {
  cd "${srcdir}/remya-launcher"
  fvm install
  fvm flutter pub get --enforce-lockfile
  fvm flutter build linux --release
}
