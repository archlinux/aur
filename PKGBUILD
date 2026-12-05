

pkgname=linuxviewer-git
pkgver=0.3.32.r4.g04873b5
pkgrel=1
pkgdesc="UltraViewer-compatible remote desktop for Linux"
arch=('x86_64' 'aarch64')
url="https://github.com/DeanOpen/MacViewer"
license=('MIT')
options=('!lto')
depends=(
  'glibc'
  'libgcc'
  'alsa-lib'
  'libpipewire'
  'hicolor-icon-theme'
)
optdepends=(
  'wayland: Wayland client support'
  'xdg-desktop-portal: desktop portal integration'
)
makedepends=(
  'cargo'
  'pkgconf'
  'alsa-lib'
  'libpipewire'
  'libxcb'
  'libxkbcommon'
)
provides=('linuxviewer')
conflicts=('linuxviewer')
replaces=('linuxviewer')
source=("${pkgname}::git+https://github.com/DeanOpen/MacViewer.git")
sha256sums=('SKIP')

pkgver() {
  cd "${srcdir}/${pkgname}"
  git describe --long --tags --abbrev=7 2>/dev/null | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g' ||
    printf "0.r%s.g%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

prepare() {
  cd "${srcdir}/${pkgname}/LinuxViewer"
  export CARGO_HOME="${srcdir}/cargo-home"
  cargo fetch --locked
}

build() {
  cd "${srcdir}/${pkgname}/LinuxViewer"
  export CARGO_HOME="${srcdir}/cargo-home"

  cargo build --release --locked
}

package() {
  local repo_dir="${srcdir}/${pkgname}"

  install -Dm755 "${repo_dir}/LinuxViewer/target/release/linuxviewer" \
    "${pkgdir}/usr/bin/linuxviewer"
  install -Dm644 "${repo_dir}/LICENSE" \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 "${repo_dir}/LinuxViewer/README.md" \
    "${pkgdir}/usr/share/doc/${pkgname}/README.md"
  install -Dm644 "${repo_dir}/docs/images/app-icon.png" \
    "${pkgdir}/usr/share/icons/hicolor/256x256/apps/linuxviewer.png"

  install -Dm644 /dev/stdin "${pkgdir}/usr/share/applications/linuxviewer.desktop" <<'DESKTOP'
[Desktop Entry]
Type=Application
Name=LinuxViewer
Comment=UltraViewer-compatible remote desktop
Exec=linuxviewer %U
Icon=linuxviewer
Terminal=false
Categories=Network;RemoteAccess;
Keywords=remote;desktop;ultraviewer;vnc;
DESKTOP
}
