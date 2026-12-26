# Maintainer: Janek Thomaschewski <janek@thomaschewski.dev>
# Co-Maintainer: Valentyn S. <vt.sin@protonmail.com>
# Contributor: Steve Engledow <steve@engledow.me>

pkgname=amazon-workspaces-bin
pkgver=2026.1.5766
_debrel=1
pkgrel=1
pkgdesc='Amazon WorkSpaces client (DCV only)'
arch=('x86_64')
url='https://clients.amazonworkspaces.com/'
license=('LicenseRef-Amazon-WorkSpaces')
depends=(
  'alsa-lib'
  'gst-plugins-base-libs'
  'gtk3'
  'libpulse'
  'libvdpau'
  'nss'
  'openssl-3'
  'pcsclite'
  'webkit2gtk-4.1'
)
options=('!strip' '!debug')
source=("https://d3nt0h4h6pmmc4.cloudfront.net/ubuntu/dists/noble/main/binary-amd64/workspacesclient_${pkgver}-${_debrel}_amd64.ubuntu2404.deb")
sha256sums=('fe6c460136661eca39d4681ce3c02aec16c84163c306cf3e67ca23df42e89da1')

package() {
  bsdtar -xf data.tar.zst -C "$pkgdir"

  local libdir="$pkgdir/usr/lib/x86_64-linux-gnu/workspacesclient"
  local datadir="$pkgdir/usr/share/workspacesclient"

  # Built against Ubuntu-only sonames (libselinux, libjbig, libicu74, libxml2.so.2);
  # use the Arch libraries instead. pcre2 has to match the system glib, and the
  # bundled fontconfig is too old for the system font configuration.
  rm "$libdir"/lib{glib,gio,gobject,gmodule,gthread}-2.0.so.0 \
     "$libdir"/lib{fontconfig.so.1,harfbuzz-icu.so.0,pcre2-8.so.0,rsvg-2.so.2,tiff.so.6}

  # What the deb does in postinst
  LD_LIBRARY_PATH="$libdir:$LD_LIBRARY_PATH" "$libdir/gdk-pixbuf-query-loaders" \
    "$libdir"/gdk-pixbuf-2.0/2.10.0/loaders/*.so \
    | sed "s|$pkgdir||g" > "$libdir/gdk-pixbuf-2.0/2.10.0/loaders.cache"
  glib-compile-schemas "$datadir/schemas"
  sed -i 's/workspacesclientdcv/workspacesclient/g' \
    "$datadir/extensions/com.amazon.dcv.webrtc.extension.manifest.json"

  install -d "$pkgdir/usr/share/licenses/$pkgname"
  ln -s /usr/share/workspacesclient/{license/EULA.txt,third-party-licenses.txt} \
    "$pkgdir/usr/share/licenses/$pkgname/"
}
