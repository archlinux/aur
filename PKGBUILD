# Maintainer: Plotune
pkgname=plotune-bin
pkgver=2.0.10
pkgrel=1
pkgdesc='Signal recording, plotting and analysis for CAN, USB CAN interfaces, serial and PLTX recordings'
arch=('x86_64')
url='https://plotune.net'
license=('LicenseRef-Proprietary' 'EPL-2.0' 'BSD-3-Clause')
# WebKitGTK only suggests the GStreamer plugins. Without gst-plugins-good (autoaudiosink) its web process aborts when a video
# opens and the window freezes (#428); without gst-libav H.264 and H.265 do not play on a PC without hardware decoding.
depends=('webkit2gtk-4.1' 'gst-plugins-good' 'gst-libav' 'gtk3' 'glib2' 'cairo' 'gdk-pixbuf2' 'libsoup3' 'libusb' 'dbus' 'gcc-libs' 'glibc')
optdepends=('gnome-keyring: keeps the sign-in in the Secret Service keyring (or another Secret Service provider)')
provides=('plotune')
conflicts=('plotune')
options=('!strip' '!debug')
install=plotune-bin.install
# The stable download route answers with the latest Linux build only; the file name pins this version's .deb.
source=("plotune-desk_${pkgver}_amd64.deb::https://api.plotune.net/v1/desk/download/linux")
sha256sums=('319b85363fc83321f44f8402cfcb010bc699b0a140ae93a592be8c0ddb0c2668')
noextract=("plotune-desk_${pkgver}_amd64.deb")

package() {
  bsdtar -xOf "plotune-desk_${pkgver}_amd64.deb" 'data.tar.*' | bsdtar -xf - -C "$pkgdir"
  # A LicenseRef licence is installed under /usr/share/licenses on Arch; the .deb's copyright file states it.
  install -Dm644 "$pkgdir/usr/share/doc/plotune/copyright" "$pkgdir/usr/share/licenses/$pkgname/copyright"
  # Arch has no plugdev group; the udev rule (usr/lib/udev/rules.d/70-plotune-can.rules) gives the supported USB CAN
  # interfaces to it.
  install -dm755 "$pkgdir/usr/lib/sysusers.d"
  echo 'g plugdev - -' > "$pkgdir/usr/lib/sysusers.d/plotune.conf"
}
