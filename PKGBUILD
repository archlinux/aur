# Maintainer: Zhen Ju (crystaldust) <crystaldust@users.noreply.github.com>
# Contributor: MareDevi <me@maredevi.moe> (uu-remote-official-bin Debian repackaging)
#
# All-in-one Arch Linux package combining:
#   1. Official NetEase UU Remote (uuyc / 网易UU远程) Linux client & host daemon
#   2. uuyc-hyprland-bridge: In-process Hyprland C++ compositor plugin for native
#      screen capture, multi-monitor awareness, and keyboard/mouse input injection
#
# Features provided by this package:
# - Official NetEase UU Remote Client & Host: Full official GUI client, WebView login,
#   and systemd host supervisor (`uuyc.socket` / `uuyc.service`).
# - Native Hyprland Compositor Identity (SO_PEERCRED): Runs in-process inside Hyprland
#   so `uuyc_server`'s Wayland socket PID verification against D-Bus owners succeeds natively.
# - org.gnome.Mutter.DisplayConfig: Exposes live Hyprland monitor topology, modes,
#   refresh rates, fractional scaling, rotation/transforms, and hotplug events (MonitorsChanged).
# - org.gnome.Mutter.ScreenCast: Creates non-interactive PipeWire screen-capture streams per
#   monitor via xdg-desktop-portal-hyprland (restore_data v3) with embedded cursor support.
# - org.gnome.Mutter.RemoteDesktop: Injects keyboard events (with live XKB keymap and
#   CapsLock/NumLock state), mouse buttons, relative and multi-monitor absolute pointer motion,
#   and smooth/discrete scroll events via zwp_virtual_keyboard_v1 and zwlr_virtual_pointer_v1.
#
# If you prefer to keep `uu-remote-official-bin` installed separately and only add the
# Hyprland bridge plugin on top, install `uu-remote-official-bin-hyprland-patch` instead.

pkgname=uu-remote-official-bin-hyprland
_bridge_name=uuyc-hyprland-bridge
_bridge_ver=0.1.3
pkgver=4.53.0.8311
pkgrel=1
pkgdesc='Official NetEase UU Remote (UU远程) Linux client bundled with native Hyprland ScreenCast & virtual input bridge plugin'
arch=('x86_64')
url='https://github.com/crystaldust/uuyc-hyprland-bridge'
license=('custom' 'MIT')
depends=(
  # Official NetEase UU Remote dependencies
  'glibc' 'gcc-libs' 'libatomic' 'systemd' 'systemd-libs'
  'ca-certificates' 'curl' 'dbus' 'glib2' 'fontconfig' 'freetype2'
  'cairo' 'libpng' 'zlib' 'zstd' 'xz'
  'libx11' 'libxcb' 'libxext' 'libxfixes' 'libxi' 'libxrender' 'libxrandr' 'libxres'
  'xcb-util' 'xcb-util-image' 'xcb-util-keysyms' 'xcb-util-renderutil' 'xcb-util-wm'
  'libxkbcommon' 'libxkbcommon-x11' 'libdrm' 'libglvnd' 'vulkan-icd-loader'
  'libpulse' 'webkit2gtk-4.1' 'bubblewrap' 'apparmor' 'xkeyboard-config'
  # Hyprland Mutter D-Bus bridge plugin dependencies
  'hyprland' 'xdg-desktop-portal-hyprland' 'pipewire' 'libpipewire' 'wayland'
)
makedepends=(
  'libarchive'
  'cmake'
  'pkgconf'
  'wayland-protocols'
)
optdepends=(
  'xdg-desktop-portal: native file dialogs via the xdgdesktopportal platform theme'
  'ibus: CJK input in the Qt 5 client when ibus is your input method'
  'qt5-translations: Qt 5 UI strings in non-English locales'
)
provides=(
  'uuyc'
  'uuyc-bin'
  'uu-remote-official-bin'
  'uuyc-hyprland-bridge'
  'uu-remote-official-bin-hyprland-patch'
)
conflicts=(
  'uuyc'
  'uuyc-bin'
  'uu-remote-official-bin'
  'uuyc-hyprland-bridge'
  'uu-remote-official-bin-hyprland-patch'
)
options=('!strip' '!debug')
install="$pkgname.install"
noextract=("uuyc-${pkgver}.deb")
source=(
  "uuyc-${pkgver}.deb::https://api.nrd.nie.163.com/api/v1/release/dl/8?channel=gwqd"
  "${_bridge_name}-${_bridge_ver}.tar.gz::${url}/archive/refs/tags/v${_bridge_ver}.tar.gz"
  '90-uuyc-hyprland-bridge.hook'
)
sha256sums=(
  '1a12441fc115fd023840990afc94afdc2feeb28a211a4f9d624685f4cb4b215c'
  '33b77b4de39bbdd4ea8ed32306a48f4995bb8f91fc514015958edfc0355c6a8d'
  'eebc4088c2b6a7b14d5284baeaf810b4e365223728d8939f0699927830ec67e0'
)

prepare() {
  local deb_ver
  deb_ver=$(bsdtar -xOf "$srcdir/uuyc-${pkgver}.deb" control.tar.zst \
    | bsdtar -xOf - ./control \
    | sed -n 's/^Version:[[:space:]]*//p')
  if [[ "${deb_ver%-*}" != "$pkgver" ]]; then
    error "Upstream uuyc.deb version (${deb_ver}) does not match pkgver (${pkgver})"
    return 1
  fi
}

build() {
  cmake -S "${srcdir}/${_bridge_name}-${_bridge_ver}" -B "${srcdir}/bridge-build" \
    -DCMAKE_BUILD_TYPE=Release \
    -DCMAKE_INSTALL_PREFIX=/usr \
    -DBUILD_SELFTEST=OFF \
    -DBUILD_TESTS=OFF
  cmake --build "${srcdir}/bridge-build"
}

package() {
  # 1. Extract official NetEase UU Remote FHS payload
  bsdtar -xf "$srcdir/uuyc-${pkgver}.deb" -C "$srcdir" data.tar.zst
  bsdtar -xf "$srcdir/data.tar.zst" -C "$pkgdir"
  rm -f "$srcdir/data.tar.zst"

  if [[ -d "$pkgdir/lib" ]]; then
    install -dm755 "$pkgdir/usr/lib/systemd/system"
    mv "$pkgdir/lib/systemd/system/"* "$pkgdir/usr/lib/systemd/system/"
    rm -rf "$pkgdir/lib"
  fi

  # 2. Install compiled Hyprland bridge plugin (.so) & strip unneeded symbols
  DESTDIR="${pkgdir}" cmake --install "${srcdir}/bridge-build"
  strip --strip-unneeded "${pkgdir}/usr/lib/${_bridge_name}/${_bridge_name}.so"

  if [[ -d "${pkgdir}/usr/share/licenses/${_bridge_name}" ]]; then
    install -dm755 "${pkgdir}/usr/share/licenses/${pkgname}"
    mv "${pkgdir}/usr/share/licenses/${_bridge_name}/LICENSE" \
      "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE.bridge.MIT"
    rmdir "${pkgdir}/usr/share/licenses/${_bridge_name}"
  fi
  ln -sf /opt/uuyc/bin/licenses.txt \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE.uuyc"

  install -Dm644 "${srcdir}/90-uuyc-hyprland-bridge.hook" \
    "${pkgdir}/usr/share/libalpm/hooks/90-uuyc-hyprland-bridge.hook"
}
