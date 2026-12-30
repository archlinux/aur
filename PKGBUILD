pkgname=zest-desktop
pkgver=0.1.1
pkgrel=1
pkgdesc="Zest desktop: zestwm session with shell, portal, login screen, keyring, terminal, file browser, image viewer and audio patchbay"
arch=('any')
url="https://github.com/lemonxah/zestwm"
license=('MIT')
depends=(
  'cliphist'
  'libpulse'
  'sh'
  'systemd'
  'wl-clipboard'
  'zestbay'
  'zestfiles'
  'zestlogin'
  'zestportal'
  'zestsecrets'
  'zestshell'
  'zestterm'
  'zestview'
  'zest-wallpapers'
  'zestwm>=0.1.8'
)
optdepends=(
  'adw-gtk-theme: light and dark GTK 3 programs'
  'bluez-utils: Bluetooth'
  'bubblewrap: GIFs and videos as wallpaper, together with ffmpeg'
  'ffmpeg: GIFs and videos as wallpaper, and recordings of the screen'
  'networkmanager: Wi-Fi, networks and VPN in the shell'
  'papirus-icon-theme: icons in the colour of the wallpaper'
  'pipewire-pulse: volume control with PipeWire'
  'power-profiles-daemon: power profiles'
  'upower: batteries'
  'wireplumber: session manager of PipeWire'
  'zestpen: Android tablet as a drawing tablet'
)
install="$pkgname.install"
source=('LICENSE' 'shell.toml' 'wallpaper.toml' 'zest-session' 'zest.desktop' 'zestwm.toml')
sha256sums=(
  '0b2c4c072de201ecdfcb42f3abe855d71263f23a98c306a5e2f4abebab02be2a'
  '8958891b302e19da8ca71a48717b49f9a406736d323e7f875b5fafb66d4bf1e5'
  '06bb0cba23a6325d0c27206ee4433abd206f9d69706317ed66b5ee2b5fb8f9c0'
  'e38dc8d01aca71449bd17f2da526523faacff248e043b7d175828bfc237a8d68'
  '04980b2412f9bb914fb10939c3472e93b4476271c059a696abe741a0bc9e8738'
  '583e06e9f9eb71f5615f0fccc4ff896dac5917ca0008525c2dae1619f0c07040'
)

package() {
  install -Dm755 zest-session "$pkgdir/usr/bin/zest-session"
  install -Dm644 zest.desktop "$pkgdir/usr/share/wayland-sessions/zest.desktop"
  install -Dm644 -t "$pkgdir/usr/share/$pkgname" shell.toml wallpaper.toml zestwm.toml
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
