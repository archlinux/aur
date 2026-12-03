# Maintainer: Jason Go <jasongo@jasongo.net>
# Contributor: Sandor Nagy <sandor[dot]nagy[at]kdemail[dot]net>
# Contributor: Mladen Pejaković <pejakm[at]autistici[dot]org>
# Contributor: Morealaz <morealaz@gmail.com>
# Contributor: Lev Lybin <lev.lybin@gmail.com>
# Contributor: Özgür Sarıer <ozgursarier1011601115[at]gmail[dot]com>

pkgname=viber
pkgver=29.7.0.15
pkgrel=2
pkgdesc="Free and secure calls and messages to anyone, anywhere, on any device and network, in any country!"
arch=('x86_64')
url='https://www.viber.com'
license=('LicenseRef-Viber-TOS')
depends=(
  'libxml2-legacy'
  'libxslt'
  'libxss'
  'qt6-multimedia'
)
optdepends=(
  'xdg-utils: Open links in the default browser'
  'xdg-desktop-portal: Enable screen sharing on Wayland'
  'pipewire: Enable screen sharing on Wayland'
  'gnome-shell-extension-appindicator: To show tray icon in GNOME'
  'epiphany: Browse external links and media'
  'firefox: Browse external links and media'
  'konqueror: Browse external links and media'
  'qt6-multimedia-ffmpeg: FFMpeg backend for qt6-multimedia'
  'qt6-multimedia-gstreamer: Gstreamer backend for qt6-multimedia'
  'gst-plugins-bad: For camera and playback compatibility with gstreamer backend'
  'gst-plugins-ugly: For camera and playback compatibility with gstreamer backend'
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
            'dff778844ee85c120bf24dbe1cfdc105d5dcf7f17b5253d50273b125cecfcbb3'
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
  cp -dr --no-preserve=ownership {opt,usr} "$pkgdir"

  # Copy Viber.svg to viber.svg so Icon=viber in viber.desktop can find it
  cp "$pkgdir/usr/share/icons/hicolor/scalable/apps/Viber.svg" "$pkgdir/usr/share/icons/hicolor/scalable/apps/viber.svg"

  # Copy proprietary license file
  install -Dm644 LicenseRef-Viber-TOS.txt "$pkgdir/usr/share/licenses/viber/LICENSE"
}
