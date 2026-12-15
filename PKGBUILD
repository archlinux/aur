# Maintainer: Remy Huang <me@remya.top>
pkgname=remya-screen-capture
pkgdesc="Screen capture, recording and editing for Hyprland"
_app_id=remya_screen_capture
_upstream_ver=0.6.0
pkgver=0.6.0
pkgrel=1
arch=('x86_64')
url="https://github.com/remya-apps/remya-screen-capture"
license=('LicenseRef-PolyForm-Noncommercial-1.0.0')
depends=('remya-core>=0.5.0' 'gtk3' 'gtk-layer-shell>=0.6' 'wayland' 'hyprland' 'grim>=1.5'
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

_core_ver=0.5.0
makedepends=('clang' 'cmake' 'fvm' 'ninja' 'rustup' 'wayland-protocols')
conflicts=('remya-screen-capture-bin' 'remya-screen-capture-git')
source=("remya-screen-capture-${_upstream_ver}.tar.gz::${url}/archive/refs/tags/v${_upstream_ver}.tar.gz"
        "remya-core-${_core_ver}.tar.gz::https://github.com/remya-apps/remya-core/archive/refs/tags/v${_core_ver}.tar.gz")
sha256sums=('33d80d174105eb643f9c0909bed9f5679c6c58058e4c7745ba8f9504a376bd23'
            '861222435c20b9e54209be003bc8a9dc9702c15d9c76b241e56c0264273c2cd4')
_srcdir="remya-screen-capture-${_upstream_ver}"

prepare() {
  ln -sfnT "remya-core-${_core_ver}" "${srcdir}/remya-core"
}

build() {
  cd "${srcdir}/remya-screen-capture-${_upstream_ver}"
  fvm install
  fvm flutter pub get --enforce-lockfile
  fvm flutter build linux --release
}
