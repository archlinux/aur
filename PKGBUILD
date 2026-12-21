# Maintainer: Zhen Ju (crystaldust) <crystaldust@users.noreply.github.com>
#
# Companion Hyprland compositor plugin for uu-remote-official-bin (NetEase UU Remote / 网易UU远程).
#
# Features provided by this package:
# - Native Compositor Identity (SO_PEERCRED): Runs in-process inside Hyprland so
#   uuyc_server's Wayland socket PID verification against D-Bus service owners passes natively.
# - org.gnome.Mutter.DisplayConfig: Exposes live Hyprland monitor topology, modes,
#   refresh rates, fractional scaling, rotation/transforms, and hotplug events (MonitorsChanged).
# - org.gnome.Mutter.ScreenCast: Creates non-interactive PipeWire screen-capture streams per
#   monitor via xdg-desktop-portal-hyprland (restore_data v3) with embedded cursor support.
# - org.gnome.Mutter.RemoteDesktop: Injects keyboard events (with live XKB keymap and
#   CapsLock/NumLock state), mouse buttons, relative and multi-monitor absolute pointer motion,
#   and smooth/discrete scroll events via zwp_virtual_keyboard_v1 and zwlr_virtual_pointer_v1.
#
# For an all-in-one package that bundles both the official UU Remote client and this plugin,
# install `uu-remote-official-bin-hyprland` instead.

pkgname=uu-remote-official-bin-hyprland-patch
_upstream_name=uuyc-hyprland-bridge
pkgver=0.1.1
pkgrel=1
pkgdesc='Hyprland bridge plugin for official UU Remote (UU远程): PipeWire ScreenCast, virtual input & monitor D-Bus adapter'
arch=('x86_64' 'aarch64')
url='https://github.com/crystaldust/uuyc-hyprland-bridge'
license=('MIT')
depends=(
  'uu-remote-official-bin'
  'hyprland'
  'xdg-desktop-portal-hyprland'
  'pipewire'
  'libpipewire'
  'glib2'
  'json-glib'
  'wayland'
  'libxkbcommon'
  'gcc-libs'
  'glibc'
)
makedepends=(
  'cmake'
  'pkgconf'
  'wayland-protocols'
)
provides=('uuyc-hyprland-bridge')
conflicts=('uuyc-hyprland-bridge' 'uu-remote-official-bin-hyprland')
install="$pkgname.install"
source=(
  "${_upstream_name}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz"
  '90-uuyc-hyprland-bridge.hook'
)
sha256sums=(
  'f1fffae4869591396fe48a60cefc0954e19837853b7d82d25b9152ea74518f32'
  'eebc4088c2b6a7b14d5284baeaf810b4e365223728d8939f0699927830ec67e0'
)

build() {
  cmake -S "${srcdir}/${_upstream_name}-${pkgver}" -B "${srcdir}/build" \
    -DCMAKE_BUILD_TYPE=Release \
    -DCMAKE_INSTALL_PREFIX=/usr \
    -DBUILD_SELFTEST=OFF \
    -DBUILD_TESTS=OFF
  cmake --build "${srcdir}/build"
}

package() {
  DESTDIR="${pkgdir}" cmake --install "${srcdir}/build"

  # Relocate license under $pkgname per Arch packaging guidelines
  if [[ -d "${pkgdir}/usr/share/licenses/${_upstream_name}" ]]; then
    install -dm755 "${pkgdir}/usr/share/licenses/${pkgname}"
    mv "${pkgdir}/usr/share/licenses/${_upstream_name}/"* "${pkgdir}/usr/share/licenses/${pkgname}/"
    rmdir "${pkgdir}/usr/share/licenses/${_upstream_name}"
  fi

  install -Dm644 "${srcdir}/90-uuyc-hyprland-bridge.hook" \
    "${pkgdir}/usr/share/libalpm/hooks/90-uuyc-hyprland-bridge.hook"
}
