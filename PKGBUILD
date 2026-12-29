# Maintainer: 0x7C2f <https://github.com/0x7C2f>
pkgname=bloodshell-git
pkgver=0.1.0.r0.ga14fbd8
pkgrel=1
pkgdesc="Minimal native GPU terminal emulator written in Blood"
arch=('x86_64')
url="https://github.com/0x7C2f/bloodshell"
license=('LicenseRef-custom')
depends=(
  'wgpu-native>=29'
  'wayland'
  'libxcb'
  'libxkbcommon'
  'freetype2'
  'harfbuzz'
  'fontconfig'
  'vulkan-icd-loader'
)
makedepends=('git' 'clang')
provides=('bloodshell')
conflicts=('bloodshell')
source=("${pkgname}::git+https://github.com/0x7C2f/bloodshell.git")
sha256sums=('SKIP')

pkgver() {
  cd "${srcdir}/${pkgname}"
  printf "0.1.0.r%s.g%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

build() {
  cd "${srcdir}/${pkgname}"
  if ! command -v blood >/dev/null 2>&1; then
    echo "error: the 'blood' compiler (v0.0.26+) must be installed and on PATH" >&2
    return 1
  fi
  blood pkg lock
  blood build -o "${srcdir}/bs"
}

package() {
  install -Dm755 "${srcdir}/bs" "${pkgdir}/usr/bin/bs"
  ln -s bs "${pkgdir}/usr/bin/bloodshell"
  install -Dm644 /dev/stdin "${pkgdir}/usr/share/applications/bloodshell.desktop" <<'EOF'
[Desktop Entry]
Type=Application
Name=BloodShell
GenericName=Terminal Emulator
Comment=Minimal native GPU terminal emulator written in Blood
Exec=/usr/bin/bs
Icon=utilities-terminal
Terminal=false
Categories=System;TerminalEmulator;
NoDisplay=false
EOF
}
