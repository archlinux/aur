# Maintainer: ray0rfire
# hyprland-plus on top of Hyprland's development branch, from the dev branch of the repository below.
# The "Update dev" workflow fills in pkgver, pkgrel, _commit and _toolkit_lua. pkgver is
# <Hyprland version>.p<plus version>, and pkgrel counts the builds of it.
pkgname=hyprland-plus-git
pkgver=0.57.2.p8
pkgrel=1
_commit=907a5b505db7a7c686f9ffa4a881e12cab73d29f
_toolkit_lua=71f36adbbc6a7bde43b662d0db268f06ed5b14bf
_udis86=5336633af70f3917760a6d441ff02d93477b0c86
pkgdesc="Hyprland's development version with Halcyon window features, app-scoped pen pressure curves and Surface touchD integration"
arch=('x86_64')
url="https://github.com/trail-b1az3r/hyprland-plus"
license=('BSD-3-Clause')
depends=(
  "aquamarine>=0.16.0" cairo gcc-libs glib2 glibc glslang hyprcursor hyprgraphics hyprland-guiutils
  hyprtoolkit hyprutils hyprwire lcms2 libcanberra libdisplay-info libdrm libei libglvnd
  libinput libx11 libxcb libxcomposite libxcursor libxfixes libxkbcommon
  libxrender lua mesa muparser opengl-driver pango pixman polkit re2 readline
  sdbus-cpp seatd systemd-libs tomlplusplus util-linux-libs wayland wayland-protocols xcb-proto
  xcb-util xcb-util-errors xcb-util-image xcb-util-keysyms xcb-util-renderutil
  xcb-util-wm xorg-xwayland
)
makedepends=(cmake git glaze hyprland-protocols hyprwayland-scanner ninja xorgproto)
optdepends=(
  'hyprpm: build and install plugins'
  'xdg-desktop-portal-hyprland: xdg-desktop-portal backend for Hyprland'
)
provides=("hyprland=${pkgver%.p*}" "hyprland-plus=${pkgver}" wayland-compositor)
conflicts=('hyprland')
source=(
  "hyprland-plus::git+https://github.com/trail-b1az3r/hyprland-plus.git#commit=${_commit}"
  "udis86::git+https://github.com/canihavesomecoffee/udis86.git#commit=${_udis86}"
  "hyprtoolkit-lua::git+https://github.com/hyprwm/hyprtoolkit-lua.git#commit=${_toolkit_lua}"
)
sha256sums=('SKIP' 'SKIP' 'SKIP')

# hyprtoolkit-lua isn't in Arch's repositories, and its AUR package needs every Hyprland library as a -git package.
# So it is built here against Arch's hyprtoolkit, and only this package uses it.
_libdir=/usr/lib/hyprland-plus

prepare() {
  cd hyprland-plus
  git submodule init subprojects/udis86
  git config submodule.subprojects/udis86.url "$srcdir/udis86"
  git -c protocol.file.allow=always submodule update subprojects/udis86
}

build() {
  cmake -B toolkit-build -S hyprtoolkit-lua -G Ninja \
    -DCMAKE_BUILD_TYPE=Release \
    -DCMAKE_INSTALL_PREFIX="$srcdir/toolkit" \
    -DCMAKE_INSTALL_LIBDIR=lib \
    -DBUILD_TESTING=OFF \
    -Wno-dev
  cmake --build toolkit-build
  cmake --install toolkit-build

  PKG_CONFIG_PATH="$srcdir/toolkit/lib/pkgconfig" cmake -B build -S hyprland-plus -G Ninja \
    -DCMAKE_BUILD_TYPE=Release \
    -DCMAKE_INSTALL_PREFIX=/usr \
    -DCMAKE_INSTALL_RPATH="$_libdir" \
    -DNO_HYPRPM=1 \
    -Wno-dev
  cmake --build build
}

package() {
  DESTDIR="$pkgdir" cmake --install build
  install -d "$pkgdir$_libdir"
  cp -P toolkit/lib/libhyprtoolkit-lua.so.* "$pkgdir$_libdir/"

  cd hyprland-plus
  rm -fv "$pkgdir/usr/include/hyprland/src/version.h.in"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 CREDITS.md "$pkgdir/usr/share/licenses/$pkgname/CREDITS.md"
  install -Dm644 LICENSE-MyGlass "$pkgdir/usr/share/licenses/$pkgname/LICENSE-MyGlass"
  install -Dm644 subprojects/udis86/LICENSE "$pkgdir/usr/share/licenses/$pkgname/udis86/LICENSE"
  install -Dm644 "$srcdir/hyprtoolkit-lua/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/hyprtoolkit-lua/LICENSE"

  # Each Hyprland library at least as new as the one this was built against: unversioned, an upgrade of this
  # package alone left an older library in place and Hyprland could not start (libaquamarine.so.N not found).
  local i name version
  for i in "${!depends[@]}"; do
    name="${depends[$i]%%[<>=]*}"
    case "$name" in
      aquamarine|hyprcursor|hyprgraphics|hyprtoolkit|hyprutils|hyprwire|hyprland-guiutils)
        version="$(pacman -Q "$name" 2>/dev/null | awk '{print $2}')"
        [[ -n "$version" ]] && depends[$i]="$name>=${version%-*}" ;;
    esac
  done
}
