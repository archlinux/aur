# Maintainer: archelinux maintainers (https://github.com/archelinux/archelinux/issues)
pkgname=arche-agent-desktop
pkgver=0.1.0
pkgrel=2
_swayver=1.12
pkgdesc='Detachable Wayland desktops for local computer-use agents'
arch=('x86_64')
url='https://github.com/archelinux/archelinux'
license=('GPL-3.0-only' 'MIT')
depends=('sway' 'systemd' 'python' 'bubblewrap' 'dbus' 'wayvnc>=0.10' 'tigervnc'
         'xorg-xwayland' 'grim' 'swaybg' 'wtype' 'libxkbcommon' 'fuzzel' 'libnotify'
         'wlroots0.20' 'cairo' 'pango' 'json-c' 'pcre2' 'pixman' 'wayland'
         'libdrm' 'libevdev' 'libinput' 'libxcb' 'xcb-util-wm' 'systemd-libs')
makedepends=('meson' 'wayland-protocols')
optdepends=('foot: terminal for agent desktops' 'firefox: browser for agent desktops'
            'passt: optional network access in a private namespace')
backup=('etc/sway/config.d/90-arche-agent-desktop.conf')
options=('!debug')
source=('arche-agent-desktop::https://raw.githubusercontent.com/archelinux/archelinux/4e9930202e5288a3295de256e4cc2bf3e5b62be6/pkgs/arche-agent-desktop/arche-agent-desktop'
        'session.conf::https://raw.githubusercontent.com/archelinux/archelinux/4e9930202e5288a3295de256e4cc2bf3e5b62be6/pkgs/arche-agent-desktop/session.conf'
        '90-arche-agent-desktop.conf::https://raw.githubusercontent.com/archelinux/archelinux/4e9930202e5288a3295de256e4cc2bf3e5b62be6/pkgs/arche-agent-desktop/90-arche-agent-desktop.conf'
        "sway-$_swayver.tar.gz::https://codeload.github.com/swaywm/sway/tar.gz/refs/tags/$_swayver")
sha256sums=('f45e746181732de210ebdec3efb824df230ea0726cf738030cde53a945b71eb2' 'd711e7b070f54645cb10440b8d3596870951341db4c5424d763f7f87e8ac1ed6' '72d800d3a5e53c52061032507bb58d0d7e7e4eaf64727f35d0c15eb4188286ee' '29ca7caac960d13e02d8213418d91a5422c7c23102a283ceab944c57c5e1efcf')

build() {
  arch-meson "sway-$_swayver" build -Dwerror=false -Dsd-bus-provider=libsystemd \
    -Dswaybar=false -Dswaynag=false -Dtray=disabled -Dgdk-pixbuf=disabled \
    -Dman-pages=disabled -Ddefault-wallpaper=false
  meson compile -C build sway swaymsg
}

package() {
  install -Dm755 "$srcdir/arche-agent-desktop" "$pkgdir/usr/bin/arche-agent-desktop"
  install -Dm644 "$srcdir/session.conf" "$pkgdir/usr/share/arche/agent-desktop/session.conf"
  install -Dm644 "$srcdir/90-arche-agent-desktop.conf" "$pkgdir/etc/sway/config.d/90-arche-agent-desktop.conf"
  install -Dm755 "$srcdir/build/sway/sway" "$pkgdir/usr/lib/arche/agent-desktop/sway"
  install -Dm755 "$srcdir/build/swaymsg/swaymsg" "$pkgdir/usr/lib/arche/agent-desktop/swaymsg"
  install -Dm644 "$srcdir/sway-$_swayver/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/sway/LICENSE"
}
