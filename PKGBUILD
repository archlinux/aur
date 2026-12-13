# Maintainer: Isira Herath
#
# Prebuilt LibreWolf for ARM (aarch64) from the official upstream Linux
# arm64 tarball. Arch's own librewolf package in [extra] is x86_64 only.
# Releases: https://codeberg.org/librewolf/bsys6/releases
#
# pkgver is "<firefox version>_<librewolf release>", e.g. 161.0.1_1 for the
# upstream tag 161.0.1-1 (makepkg does not allow '-' in pkgver).

pkgname=librewolf-arm-bin
_pkgname=librewolf
epoch=1
pkgver=162.0_1
pkgrel=1
_tag=${pkgver//_/-}
pkgdesc="Community-maintained fork of Firefox, focused on privacy, security and freedom (upstream aarch64 binary)"
arch=(aarch64)
url="https://librewolf.net/"
license=(MPL-2.0)
depends=(
  alsa-lib
  at-spi2-core
  bash
  cairo
  dbus
  ffmpeg
  fontconfig
  freetype2
  gdk-pixbuf2
  glib2
  glibc
  gtk3
  hicolor-icon-theme
  libgcc
  libpulse
  libstdc++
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
  ttf-font
)
optdepends=(
  'hunspell-en_us: spell checking, American English'
  'libnotify: notification integration'
  'networkmanager: location detection via available WiFi networks'
  'speech-dispatcher: text-to-speech'
  'xdg-desktop-portal: screen sharing and file dialogs on Wayland'
)
provides=("${_pkgname}=${pkgver%_*}")
conflicts=("${_pkgname}" "${_pkgname}-bin")
backup=(
  "usr/lib/${_pkgname}/${_pkgname}.cfg"
  "usr/lib/${_pkgname}/distribution/policies.json"
)
options=(!emptydirs !strip !debug)
install="${pkgname}.install"
# LibreWolf Maintainers <gpg@librewolf.net>
validpgpkeys=('662E3CDD6FE329002D0CA5BB40339DD82B12EF16')

_dl="https://dl.librewolf.net/${_pkgname}/${_tag}"
source=("${_pkgname}.desktop")
source_aarch64=(
  "${_dl}/${_pkgname}-${_tag}-linux-arm64-package.tar.xz"
  "${_dl}/${_pkgname}-${_tag}-linux-arm64-package.tar.xz.sig"
)
sha256sums=('7d923acb667891f71477455b23977c9d97d2645de16be7d590299ede42573e0b')
sha256sums_aarch64=('0bb181153afb4b6fc8ec978849900f7646491dbb0e5b8340b71545fea77f5330'
                    'SKIP')

package() {
  local libdir="${pkgdir}/usr/lib/${_pkgname}"

  install -dm755 "${libdir}"
  cp -r "${srcdir}/${_pkgname}/." "${libdir}/"

  # Use the system hunspell dictionaries
  install -Dm644 /dev/stdin "${libdir}/browser/defaults/preferences/vendor.js" <<END
// Use system-provided dictionaries
pref("spellchecker.dictionary_path", "/usr/share/hunspell");
END

  install -Dm644 /dev/stdin "${libdir}/distribution/distribution.ini" <<END
[Global]
id=net.librewolf
version=1.0
about=LibreWolf

[Preferences]
app.distributor="LibreWolf Community"
app.distributor.channel=${_pkgname}
app.partner.librewolf=${_pkgname}
END

  # Icons shipped inside the tarball
  local size
  for size in 16 32 48 64 128; do
    install -Dm644 "${srcdir}/${_pkgname}/browser/chrome/icons/default/default${size}.png" \
      "${pkgdir}/usr/share/icons/hicolor/${size}x${size}/apps/${_pkgname}.png"
  done

  install -Dm644 "${srcdir}/${_pkgname}.desktop" \
    "${pkgdir}/usr/share/applications/${_pkgname}.desktop"

  # Launcher on PATH
  install -Dm755 /dev/stdin "${pkgdir}/usr/bin/${_pkgname}" <<END
#!/bin/sh
exec /usr/lib/${_pkgname}/${_pkgname} "\$@"
END

  # librewolf-bin is a byte-identical copy of librewolf; replace it with a
  # symlink to the launcher, as the Arch firefox package does.
  # https://bugzilla.mozilla.org/show_bug.cgi?id=658850
  ln -srf "${pkgdir}/usr/bin/${_pkgname}" "${libdir}/${_pkgname}-bin"
}
