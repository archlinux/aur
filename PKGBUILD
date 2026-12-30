pkgname=atomsk-shell-git
pkgver=1.0.0.r1.g1a369cd
pkgrel=1
pkgdesc='Hyprland and Quickshell desktop environment with dynamic theming (development version)'
arch=('x86_64' 'aarch64')
# The binary is stripped at link time, so a debug package would be empty.
options=('!debug')
url='https://github.com/kristyancarvalho/atomsk'
license=('MIT')
depends=(
  'awww'
  'bluez-utils'
  'brightnessctl'
  'cliphist'
  'git'
  'gnome-themes-extra'
  'grim'
  'hyprland'
  'hyprlock'
  'hyprpicker'
  'hyprpolkitagent'
  'jq'
  'kitty'
  'kvantum'
  'matugen'
  'networkmanager'
  'noto-fonts-emoji'
  'papirus-icon-theme'
  'playerctl'
  'power-profiles-daemon'
  'python'
  'python-pillow'
  'qt6-declarative'
  'qt5ct'
  'qt6-imageformats'
  'qt6-svg'
  'qt6ct'
  'qt6-virtualkeyboard'
  'quickshell>=0.2.0'
  'sassc'
  'satty'
  'sddm'
  'slurp'
  'thunar'
  'ttf-jetbrains-mono-nerd'
  'ttf-nerd-fonts-symbols-mono'
  'upower'
  'wireplumber'
  'wl-clipboard'
)
optdepends=(
  'chromium: default web application keybindings'
  'curl: Google Sans Flex user installer'
  'ddcutil: external monitor brightness control'
  'fastfetch: themed system information preset'
  'flatpak: Flatpak application integration'
  'foot: alternative themed terminal'
  'hyprsunset: night color mode'
  'imagemagick: generated Fastfetch logo'
  'neovim: generated NvChad palette'
  'pacman-contrib: non-blocking update checks'
  'snapper: snapshot status widget'
  'starship: generated shell prompt theme'
  'tmux: generated terminal multiplexer theme'
  'wf-recorder: screen recording'
  'xdg-desktop-portal-gtk: GTK desktop portal backend'
  'xdg-desktop-portal-hyprland: Hyprland desktop portal backend'
  'xdg-utils: default application integration'
  'zathura: generated document viewer theme'
  'zathura-pdf-mupdf: PDF support for Zathura'
)
backup=('etc/pam.d/atomsk-lock')
makedepends=('git' 'go')
provides=("atomsk-shell=${pkgver}")
conflicts=('atomsk-shell' 'hyprism-shell' 'hyprism-shell-git')
replaces=('hyprism-shell-git')
source=("git+${url}.git#branch=main")
sha256sums=('SKIP')

pkgver() {
  cd atomsk
  local tag version distance revision
  tag=$(git describe --tags --abbrev=0 --match 'v[0-9]*.[0-9]*.[0-9]*')
  version=${tag#v}
  distance=$(git rev-list --count "${tag}..HEAD")
  revision=$(git rev-parse --short=7 HEAD)
  if ((distance == 0)); then
    printf '%s' "$version"
  else
    printf '%s.r%s.g%s' "$version" "$distance" "$revision"
  fi
}

build() {
  cd atomsk
  make build GOFLAGS='-buildmode=pie -trimpath -mod=readonly -modcacherw'
}

package() {
  cd atomsk
  make install-system PREFIX=/usr DESTDIR="$pkgdir" PACKAGE_NAME="$pkgname"
  printf '%s\n' "$pkgver" >"$pkgdir/usr/share/atomsk/VERSION"
}
