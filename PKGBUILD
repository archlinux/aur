pkgname=zest-desktop
pkgver=0.1.2
pkgrel=1
pkgdesc="Zest desktop: zestwm session with shell, portal, login screen, keyring, terminal, file browser, image viewer and audio patchbay"
arch=('any')
url="https://github.com/lemonxah/zestwm"
license=('MIT')
depends=(
  'cliphist'
  'libpulse'
  'otf-hermit-nerd'
  'sh'
  'systemd'
  'wl-clipboard'
  'zestbay'
  'zestfiles'
  'zestlogin>=0.1.5'
  'zestportal'
  'zestsecrets'
  'zestshell>=0.1.11'
  'zestterm'
  'zestview'
  'zest-wallpapers'
  'zestwm>=0.1.13'
)
optdepends=(
  'adw-gtk-theme: light and dark GTK 3 programs'
  'bluez-utils: Bluetooth'
  'bubblewrap: GIFs and videos as wallpaper, together with ffmpeg'
  'ffmpeg: GIFs and videos as wallpaper, and recordings of the screen'
  'firefox: web browser of the shortcut Super+B'
  'networkmanager: Wi-Fi, networks and VPN in the shell'
  'papirus-icon-theme: icons in the colour of the wallpaper'
  'pipewire-pulse: volume control with PipeWire'
  'power-profiles-daemon: power profiles'
  'upower: batteries'
  'wireplumber: session manager of PipeWire'
  'zestpen: Android tablet as a drawing tablet'
)
backup=(
  'etc/xdg/zestshell/shell.toml'
  'etc/xdg/zestshell/wallpaper.toml'
  'etc/xdg/zestwm/config.toml'
)
install="$pkgname.install"
source=('LICENSE' 'shell.toml' 'wallpaper.toml' 'zestwm.toml')
sha256sums=('0b2c4c072de201ecdfcb42f3abe855d71263f23a98c306a5e2f4abebab02be2a'
            '928897d04e5c69c0250fed6bd1c9ce82c481b052eb67752c63b6c4b90f9ffd1e'
            '7503f23ef04148e17d7a485d2643dcc380ff2b6343cb39c5ed82137fc3ebb089'
            'b38358b4d44b190e96cddd4c09abaa2f8592b99e3a43ebbdd3873c8031e73604')

package() {
  install -Dm644 zestwm.toml "$pkgdir/etc/xdg/zestwm/config.toml"
  install -Dm644 -t "$pkgdir/etc/xdg/zestshell" shell.toml wallpaper.toml
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
