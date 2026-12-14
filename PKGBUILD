# Maintainer: Remy Huang <me@remya.top>
pkgname=remya-screen-capture-git
pkgdesc="Screen capture, recording and editing for Hyprland (git)"
_app_id=remya_screen_capture
_upstream_ver=0.6.0-dev.20261214.0
pkgver=0.6.0_dev.20261214.0.r109.g7a43713
pkgrel=1
arch=('x86_64')
url="https://github.com/remya-apps/remya-screen-capture"
license=('LicenseRef-PolyForm-Noncommercial-1.0.0')
depends=('remya-core>=0.5.0_dev.20261214.0' 'gtk3' 'gtk-layer-shell>=0.6' 'wayland' 'hyprland' 'grim>=1.5'
         'wl-clipboard' 'libpulse' 'pipewire' 'pipewire-audio' 'fontconfig' 'gpu-screen-recorder'
         'ffmpeg' 'mpv' 'libepoxy' 'xdg-utils' 'glibc' 'gcc-libs')
optdepends=(
  'inter-font: default display font'
  'ttf-jetbrains-mono: default monospace font'
  'noto-fonts-emoji: default emoji font'
  'noto-fonts-cjk: default CJK fonts'
)
options=('!strip')

package() {
  cd "${srcdir}/${_srcdir}"
  install -d "${pkgdir}/usr/lib/${_app_id}" "${pkgdir}/usr/bin"
  cp -a build/linux/x64/release/bundle/. "${pkgdir}/usr/lib/${_app_id}/"
  ln -s "/usr/lib/${_app_id}/${_app_id}" "${pkgdir}/usr/bin/${_app_id}"
  install -Dm644 linux/packaging/top.remya.screen_capture.desktop \
    "${pkgdir}/usr/share/applications/top.remya.screen_capture.desktop"
  install -Dm644 linux/packaging/remya-screen-capture.json "${pkgdir}/usr/share/remya/apps/remya-screen-capture.json"
  install -Dm644 assets/icons/app_icon.svg \
    "${pkgdir}/usr/share/icons/hicolor/scalable/apps/top.remya.screen_capture.svg"
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 assets/licenses/material-symbols.txt \
    "${pkgdir}/usr/share/licenses/${pkgname}/material-symbols.txt"
  install -Dm644 lib/src/rust/capture/THIRD_PARTY_NOTICES.txt \
    "${pkgdir}/usr/share/licenses/${pkgname}/rust-dependencies.txt"
}

_core_ver=0.5.0-dev.20261214.0
makedepends=('clang' 'cmake' 'fvm' 'git' 'ninja' 'rustup' 'wayland-protocols')
provides=('remya-screen-capture')
conflicts=('remya-screen-capture' 'remya-screen-capture-bin')
source=(
  "git+${url}.git"
  "git+https://github.com/remya-apps/remya-core.git#tag=v${_core_ver}"
)
sha256sums=('SKIP' 'SKIP')
_srcdir="remya-screen-capture"

pkgver() {
  cd "${srcdir}/remya-screen-capture"
  local ver
  ver=$(sed -n 's/^version:[[:space:]]*//p' pubspec.yaml | head -n1 | tr '-' '_')
  printf "%s.r%s.g%s" "${ver}" "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

build() {
  cd "${srcdir}/remya-screen-capture"
  fvm install
  fvm flutter pub get --enforce-lockfile
  fvm flutter build linux --release
}
