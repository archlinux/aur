# Maintainer: Jonathan Lahav <j.lahav@gmail.com>

pkgname=owlbox
pkgver=0.10.0
pkgrel=1
pkgdesc="Stacking Wayland compositor based on Openbox, compatible with its config and themes (not Openbox itself)"
arch=('x86_64' 'aarch64')
url="https://github.com/SoleSoul/owlbox"
license=('GPL-2.0-or-later')
depends=('wlroots0.20' 'libinput' 'libxkbcommon' 'pixman' 'glib2' 'libxml2'
         'pango' 'cairo' 'librsvg' 'libsfdo' 'xcb-util-wm' 'wayland')
makedepends=('meson' 'wayland-protocols')
checkdepends=('foot' 'grim' 'python-cairo' 'python-gobject')
optdepends=('xorg-xwayland: X applications'
            'xdg-desktop-portal-wlr: screenshots and screen sharing'
            'wireplumber: screen sharing (connects the streams)'
            'xdg-desktop-portal-gtk: file choosers and other portals'
            'python-gobject: owlbox Settings'
            'gtk4: owlbox Settings'
            'foot: a terminal emulator (or any other, set TERMINAL)'
            'grim: screenshots (Print Screen)'
            'slurp: screenshots of an area'
            'wl-clipboard: screenshots copied to the clipboard'
            "libpulse: the volume keys and owlbox Settings' Sound page (pactl)"
            'playerctl: the media keys'
            "brightnessctl: the brightness keys (a laptop's screen)"
            'ddcutil: the brightness of external monitors'
            'polkit-gnome: password prompts for administrator actions'
            'swaylock: locking the screen'
            'libnotify: the volume, brightness and screenshot notifications'
            'swaybg: a wallpaper'
            'waybar: the panels (see /usr/share/owlbox/examples)'
            'fuzzel: the launcher tapping Super shows'
            'fcitx5: input methods'
            'openbox: more themes')
backup=('etc/xdg/owlbox/rc.xml' 'etc/xdg/owlbox/menu.xml'
        'etc/xdg/owlbox/autostart' 'etc/xdg/owlbox/environment')
# owbox-git built owlbox's files from r43 until it was pinned
conflicts=('owbox-git>=0.9.0.r43')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('f105482dec65374a8305580681b14346ea50e345e26b322c67399107c3533b1b')

build() {
  arch-meson "$pkgname-$pkgver" "$pkgname-$pkgver/build"
  meson compile -C "$pkgname-$pkgver/build"
}

check() {
  cd "$pkgname-$pkgver"
  # the smoke test runs owlbox on the headless backend
  export XDG_RUNTIME_DIR="$(mktemp -d)"
  chmod 700 "$XDG_RUNTIME_DIR"
  tests/smoke.py
}

package() {
  cd "$pkgname-$pkgver"
  meson install -C build --destdir "$pkgdir"
  install -Dm644 -t "$pkgdir/usr/share/doc/$pkgname" README.md CHANGELOG.md docs/*.md
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
