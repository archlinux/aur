epoch=1
pkgname=konform-browser-bin
_pkgname="${pkgname//-bin/""}"
# Maintainer: konvix <busybeaver@2mail.co>
__pkgname=konform
provides=("${_pkgname}")
conflicts=("${_pkgname}")
pkgver=153.9.0_100
_konformver="${pkgver%_*}"
_konformrel="${pkgver#*_}"
pkgrel=1
pkgdesc="Community-maintained fork of Firefox, focused on privacy, security and freedom."
url="https://codeberg.org/konform-browser"
arch=(x86_64 aarch64)
license=(MPL-2.0)
depends=(
  dbus
  at-spi2-core
  fontconfig
  freetype2
  gdk-pixbuf2
  glib2
  glibc
  gtk3
  hicolor-icon-theme
  libasound.so
  libgcc_s.so=1
  libcairo.so
  libpulse
  libstdc++.so=6
  libvpx.so
  libwebp.so
  libx11
  libxcb
  libxcomposite
  libxdamage
  libxext
  libxfixes
  libxrandr
  libxss
  libxt
  mime-types
  nspr
  nss
  pango
  pixman
  sh
  zlib
)
makedepends=(git)
optdepends=(
  'hunspell-dictionary: Spell checking'
  'ffmpeg: additional video and audio codec support'
  'openh264: H264 video decoding support'
  'libnotify: Notification integration'
  'networkmanager: Location detection via available WiFi networks'
  'pulseaudio: Audio support'
  'speech-dispatcher: Text-to-Speech'
  'startup-notification'
  'xdg-desktop-portal: Screensharing with Wayland'
  'firefox-ublock-origin: Content filter extension'
  'firefox-noscript: Selectively enable javascript on pages'
  'firefox-decentraleyes: Local emulation of Content Delivery Networks'
)
validpgpkeys=('9511FD9BD64CCF171F0B28A72B6FD58B41A0E262') # konform release keys (./konform-cb-release.asc)
backup=('usr/lib/konform/librewolf.cfg'
      'usr/lib/konform/distribution/policies.json')
options=(!emptydirs)


_base_url="https://codeberg.org/api/packages/${_pkgname}/generic/${_pkgname}/${_konformver}-${_konformrel}"
_uploadpath_aarch64=${_base_url}/${_pkgname}-${_konformver}-${_konformrel}-linux-arm64-package.tar.xz
_uploadpath_x86_64=${_base_url}/${_pkgname}-${_konformver}-${_konformrel}-linux-x86_64-package.tar.xz
_uploadpath_sig_aarch64=${_uploadpath_aarch64}.sig
_uploadpath_sig_x86_64=${_uploadpath_x86_64}.sig
_source_tag="${_konformver}.${_konformrel}"
source=(
  "git+https://codeberg.org/konform-browser/source.git#tag=${_source_tag}"
  default192x192.png
  entrypoint.sh
  "${__pkgname}.desktop"
)
source_aarch64=("${_uploadpath_aarch64}" "${_uploadpath_sig_aarch64}")
source_x86_64=("${_uploadpath_x86_64}" "${_uploadpath_sig_x86_64}")
sha512sums=('48ba16b1725b31a1f0a97a3c14015ddc7c21bb4be53550902b5d168e8023d9b51ad457efdaf1042b45ab50f29b3dc664be46b31fa65ed28ffaf2c5710c409286'
            '88bb5ea42385f7c9e3baa81ca6254d592e9cce98a657f5ec35e0425efd0b6d7a60ca1dfa5c8a55ed6ce96f799bb6d6b3741227d8c31d20ba8da548c0401d62d3'
            '97f90af6663f1e1e3467eb33e02cdba14d315fadfb751eb0c07c2fcc904d026ff56db0b32784960c08fa4bb7c541a8cb045730098502e56db68242ab35ac13e5'
            '69aea8d5910e03073d5ff9ede769cbff67a6a417ef0fdf1c1a2e8407fa901768d9245d32e7e2f0043603ef254d193f9421463929b26d37959d1438273a4c0287')
sha512sums_x86_64=('296a4ed5786da1232e54848c6130c1f97b0f66d042ef7d225e05964f6a6f8003d5c58d47bcb1fe056cd51afe94e3398886154427b400770d7af23460302c2c89'
                   'SKIP')
sha512sums_aarch64=('c5d8f7d9df225ef27ed4ce1a48ef7b30d0f63824caeeafb00bbf56f2d0272fb23a01c8813597abe28c2c3ca3f41e6aab3f0722dd4db902e83ada4b47c9efb97c'
                    'SKIP')

package() {
  install -dm 755 "${pkgdir}/usr/lib/${__pkgname}"
  install -dm 755 "${pkgdir}/usr/bin"
  cp -r "${srcdir}/${__pkgname}"/* "${pkgdir}/usr/lib/${__pkgname}"

  cd "${srcdir}/${__pkgname}"

  local vendorjs="$pkgdir/usr/lib/$__pkgname/browser/defaults/preferences/vendor.js"

  install -Dvm644 /dev/stdin "$vendorjs" <<END
// Use system-provided dictionaries
pref("spellchecker.dictionary_path", "/usr/share/hunspell");
END

local distini="$pkgdir/usr/lib/$__pkgname/distribution/distribution.ini"
  install -Dvm644 /dev/stdin "$distini" <<END

[Global]
id=org.codeberg.${_pkgname}
version=1.0
about="Konform Browser"

[Preferences]
app.distributor="Konform Konsortium"
app.distributor.channel=${_pkgname}
app.partner.konform=${_pkgname}
END

  for i in 16 32 48 64 128; do
    install -Dvm644 ${srcdir}/source/browser/branding/vendor/default$i.png \
      "$pkgdir/usr/share/icons/hicolor/${i}x${i}/apps/$__pkgname.png"
  done
  install -Dvm644 ${srcdir}/default192x192.png \
    "$pkgdir/usr/share/icons/hicolor/192x192/apps/$__pkgname.png"

  # arch upstream provides a separate svg for this. we don't have that, so let's re-use 16.png
  install -Dvm644 ${srcdir}/source/browser/branding/vendor/default16.png \
    "$pkgdir/usr/share/icons/hicolor/symbolic/apps/$__pkgname-symbolic.png"

  install -Dvm644 ${srcdir}/$__pkgname.desktop \
    "$pkgdir/usr/share/applications/$__pkgname.desktop"

  # Replace duplicate binary with wrapper
  # https://bugzilla.mozilla.org/show_bug.cgi?id=1553771
  install -Dvm755 "${srcdir}/entrypoint.sh" "$pkgdir/usr/lib/$__pkgname/${__pkgname}"

  # https://bugzilla.mozilla.org/show_bug.cgi?id=658850
  ln -srfv "${pkgdir}/usr/lib/${__pkgname}/${__pkgname}" "${pkgdir}/usr/bin/${__pkgname}"
  ln -s "${__pkgname}" "${pkgdir}/usr/bin/${_pkgname}" || true

  # Use system certificates
  local nssckbi="$pkgdir/usr/lib/$__pkgname/libnssckbi.so"
  if [[ -e $nssckbi ]]; then
    ln -srfv "$pkgdir/usr/lib/libnssckbi.so" "$nssckbi"
  fi
}
