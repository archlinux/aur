# Maintainer: Jason Go <jasongo@jasongo.net>
# Contributor: Sandor Nagy <sandor[dot]nagy[at]kdemail[dot]net>
# Contributor: Mladen Pejaković <pejakm[at]autistici[dot]org>
# Contributor: Morealaz <morealaz@gmail.com>
# Contributor: Lev Lybin <lev.lybin@gmail.com>
# Contributor: Özgür Sarıer <ozgursarier1011601115[at]gmail[dot]com>

pkgname=viber
pkgver=29.7.0.15
pkgrel=4
pkgdesc="Free and secure calls and messages to anyone, anywhere, on any device and network, in any country!"
arch=('x86_64')
url='https://www.viber.com'
license=('LicenseRef-Viber-TOS')
depends=(
  'gtk3'
  'libsm'
  'libva'
  'libxkbcommon-x11'
  'libxkbfile'
  'libxss'
  'nss'
  'pulse-native-provider' # Pipewire or PulseAudio satisfies this
  'ttf-font' # Ensure that a font is installed in minimal systems
  'xcb-util-image'
  'xcb-util-keysyms'
  'xcb-util-renderutil'
  'xcb-util-wm'
)
optdepends=(
  'xdg-utils: Open links in the default browser'
  'xdg-desktop-portal: Enable screen sharing on Wayland'
  'pipewire: Enable screen sharing on Wayland'
  'gnome-shell-extension-appindicator: To show tray icon in GNOME'
  'epiphany: Browse external links and media'
  'firefox: Browse external links and media'
  'konqueror: Browse external links and media'
  'jack2: For audio issues with pipewire-jack'
  'pipewire-jack: For audio issues with jack2'
  'pavucontrol: Manage audio devices and sound volume'
  'pipewire-pulse: pavucontrol needs this'
  'nvidia-utils: Provides VDPAU backend libvdpau_nvidia.so'
)
conflicts=('viber-appimage')
options=('!debug' '!strip')
source=(
  "viber-$pkgver.deb::https://download.cdn.viber.com/desktop/Linux/${pkgver%.*}/viber.deb"
  viber.sh.in
  LicenseRef-Viber-TOS.txt
)
sha256sums=('74024c7f1becba6f0d838641eb94289b3cdc4e840b4cb583a6f4ec5e95825bcb'
            '6e286cca04043758fbf24bc2c65cf2fae87e54e9d489ef3798aa32c94baeb44b'
            '2dea25324f68542f4073d3890203943d36af77aee1be66acf22b636b8700f942')

prepare() {
  bsdtar -xf data.tar.xz -C ./

  # Change binary path
  sed -i -e 's|Exec=/opt/viber/Viber|Exec=/usr/bin/viber|' \
         -e '/^Path=/d' \
         ./usr/share/applications/viber.desktop
}

package() {
  # Install binary wrapper
  install -Dm755 viber.sh.in "$pkgdir/usr/bin/viber"

  # Copy all deb files
  cp -a --no-preserve=ownership {opt,usr} "$pkgdir"

  # Copy Viber.svg to viber.svg so Icon=viber in viber.desktop can find it
  cp "$pkgdir/usr/share/icons/hicolor/scalable/apps/Viber.svg" "$pkgdir/usr/share/icons/hicolor/scalable/apps/viber.svg"

  # Copy proprietary license file
  install -Dm644 LicenseRef-Viber-TOS.txt "$pkgdir/usr/share/licenses/viber/LICENSE"
}
