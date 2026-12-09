# Maintainer: trail-b1az3r
pkgname=hyprland-plus-bin
pkgver=0.57.2.p5
pkgrel=1
pkgdesc="Precompiled Hyprland Plus binary package"
arch=('x86_64')
url="https://github.com/trail-b1az3r/hyprland-plus"
license=('BSD-3-Clause')
depends=(
  "aquamarine>=0.16.0" cairo glib2 glslang hyprcursor hyprgraphics hyprland-guiutils
  hyprlang hyprutils hyprwire lcms2 libcanberra libdrm libei libglvnd
  libinput libx11 libxcb libxcomposite libxcursor libxfixes libxkbcommon
  libxrender lua mesa muparser opengl-driver pango pixman re2
  tomlplusplus util-linux-libs wayland wayland-protocols xcb-proto xcb-util
  xcb-util-errors xcb-util-image xcb-util-keysyms xcb-util-renderutil
  xcb-util-wm xorg-xwayland
)
optdepends=(
  'hyprpm: build and install plugins'
  'xdg-desktop-portal-hyprland: xdg-desktop-portal backend for Hyprland'
)
provides=("hyprland=${pkgver%.p*}" wayland-compositor)
conflicts=('hyprland' 'hyprland-plus')
# Two builds of the same release: one for Arch as it is now (libjxl 0.13, through hyprgraphics), and one for a system
# still on libjxl 0.12 (Arch before 2026-11-17). The one that matches the installed libjxl is installed.
_url="https://github.com/trail-b1az3r/hyprland-plus/releases/download/v${pkgver}"
source=("hyprland-plus-${pkgver}-x86_64.pkg.tar.zst::${_url}/hyprland-plus-${pkgver}-x86_64.pkg.tar.zst"
        "hyprland-plus-${pkgver}-libjxl0.12-x86_64.pkg.tar.zst::${_url}/hyprland-plus-${pkgver}-libjxl0.12-x86_64.pkg.tar.zst")
noextract=("hyprland-plus-${pkgver}-x86_64.pkg.tar.zst" "hyprland-plus-${pkgver}-libjxl0.12-x86_64.pkg.tar.zst")
sha256sums=('SKIP' 'SKIP')

_build() {
  local jxl
  jxl="$(pacman -Q libjxl 2>/dev/null | awk '{print $2}')"
  if [[ -n "$jxl" ]] && (( $(vercmp "${jxl%-*}" 0.13) < 0 )); then
    echo "hyprland-plus-${pkgver}-libjxl0.12-x86_64.pkg.tar.zst"
  else
    echo "hyprland-plus-${pkgver}-x86_64.pkg.tar.zst"
  fi
}

package() {
  local build
  build="$(_build)"
  msg2 "Installing ${build}"
  bsdtar -xpf "$srcdir/${build}" \
    -C "$pkgdir" \
    --exclude='.PKGINFO' --exclude='.BUILDINFO' --exclude='.MTREE'
}
