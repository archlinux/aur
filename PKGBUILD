# Maintainer: shreudi
pkgname=matus-shell-git
pkgver=r21.403dc80
pkgrel=1
pkgdesc="Material 3 Expressive Quickshell desktop shell for Hyprland (git)"
arch=('x86_64')
url="https://github.com/shreudi/matus-shell"
license=('GPL-3.0-or-later')
provides=('matus-shell')
conflicts=('matus-shell')
depends=(
  'bluez'
  'bluez-utils'
  'brightnessctl'
  'cava'
  'cliphist'
  'cpupower'
  'ddcutil'
  'ffmpeg'
  'foot'
  'fish'
  'gnome-keyring'
  'gpu-screen-recorder'
  'hyprland'
  'hyprsunset'
  'jq'
  'libnotify'
  'libpulse'
  'libqalculate'
  'matugen'
  'networkmanager'
  'noto-fonts-emoji'
  'papirus-icon-theme'
  'pipewire'
  'qt6-base'
  'qt6-declarative'
  'qt6-m3shapes-git'
  'qt6-svg'
  'qt6-wayland'
  'quickshell'
  'skwd-deck-bin'
  'skwd-paper-bin'
  'slurp'
  'swappy'
  'thunar'
  'trash-cli'
  'ttf-jetbrains-mono-nerd'
  'ttf-material-symbols-variable'
  'wireplumber'
  'wl-clipboard'
  'xdg-desktop-portal-hyprland'
  'xdg-utils'
  'yad'
  'bibata-cursor-theme-bin'
  'yamis-icon-theme-git'
)
makedepends=(
  'git'
  'go'
  'qt6-shadertools'
)
optdepends=(
  'adw-gtk-theme: GTK3/GTK4 Material You theming via Matugen'
  'darkly-bin: Qt Material You style'
  'papirus-folders: Dynamic Papirus folder colors'
  'python-materialyoucolor: Terminal color harmonization'
  'qtengine: Qt theming engine for Matugen'
  'kitty: Kitty terminal config in matus-dots'
  'fish: Fish shell config in matus-dots'
  'yazi: Yazi theme in matus-dots'
  'fastfetch: Fastfetch config in matus-dots'
  'skwd-deck-steamworks-bin: Wallpaper Engine support for skwd-walld'
)
install=matus-shell.install
source=("${pkgname}::git+${url}.git")
sha256sums=('SKIP')

pkgver() {
  cd "${srcdir}/${pkgname}"
  printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

build() {
  cd "${srcdir}/${pkgname}"

  # Rebuild Qt Quick shaders against the installed qt6-shadertools
  ./scripts/internal/compile-shaders.sh

  # Build the matus Go daemon + CLI
  export CGO_ENABLED=0
  go -C backend build \
    -trimpath \
    -ldflags="-s -w -X main.version=${pkgver}" \
    -o bin/matus ./cmd/matus
}

package() {
  cd "${srcdir}/${pkgname}"

  # Binary
  install -Dm755 backend/bin/matus "${pkgdir}/usr/bin/matus"

  # System Quickshell config (/etc/xdg/quickshell/matus -> `qs -c matus`)
  install -dm755 "${pkgdir}/etc/xdg/quickshell/matus"
  cp -a quickshell/. "${pkgdir}/etc/xdg/quickshell/matus/"
  rm -f "${pkgdir}/etc/xdg/quickshell/matus/.gitignore" \
    "${pkgdir}/etc/xdg/quickshell/matus/.qmllint.ini"

  # Bundled fonts
  install -Dm644 quickshell/assets/fonts/GoogleSansFlex.ttf \
    "${pkgdir}/usr/share/fonts/matus/GoogleSansFlex.ttf"
  install -Dm644 quickshell/assets/fonts/TitanOne-Regular.ttf \
    "${pkgdir}/usr/share/fonts/matus/TitanOne-Regular.ttf"

  # License
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
