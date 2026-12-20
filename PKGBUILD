# Maintainer: screwy <me@screwy.dev>
# shellcheck shell=bash disable=SC2034,SC2154

pkgname=rufin-nightly-bin
pkgver=0.22.0.192
pkgrel=1
pkgdesc='Native music player for Jellyfin, Navidrome/OpenSubsonic, Plex, and Emby servers;  local folders,  WebDAV including a direct Nextcloud browser login path, Samba and NAS shares.'
arch=('x86_64')
url='https://rufin.app'
license=('GPL-3.0-or-later')
depends=(
  'libgcc_s.so'
  'alsa-lib'
  'glib2'
  'glibc'
  'gst-libav'
  'gst-plugins-bad'
  'gst-plugins-base'
  'gst-plugins-base-libs'
  'gst-plugins-good'
  'gst-plugins-ugly'
  'gstreamer'
  'gtk4'
  'hicolor-icon-theme'
  'libadwaita'
)
provides=("rufin-nightly=${pkgver}")
conflicts=('rufin-nightly')
options=('!strip' '!debug')
source_x86_64=("https://github.com/rufin-app/rufin-nightly/releases/download/v0.22.0.192/rufin-nightly-0.22.0.192-archlinux-x86_64.tar.zst")
sha256sums_x86_64=('60b0113d6d53632e519bf77303f8bb06b6705ab5e035fc5eadf89536e4511635')

# The app keeps to /opt/rufin-nightly, so it installs beside a released Rufin; /usr has its
# launcher, metadata, icons and the rufin-nightly command.
package() {
  cp -a "$srcdir/opt" "$srcdir/usr" "$pkgdir/"
}
