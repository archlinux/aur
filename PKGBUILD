# Maintainer: kappy <kappy777@proton.me>
# Prebuilt binary from the GitHub release; see kappastream-git to build from source.

_pkgname=kappastream
_repo="https://github.com/kappy7777/kappastream"

pkgname=${_pkgname}-bin
pkgver=1.3.0
pkgrel=1
pkgdesc="A lightweight, anonymous Twitch viewer (live stream, chat, favorites) for Linux"
arch=('x86_64')
url="${_repo}"
license=('GPL-3.0-only')
depends=(
  'streamlink'  # resolves the stream URLs
  'webkit2gtk-4.1'
  'gtk3'
  # WebKitGTK needs these for H.264/AAC decoding and audio output
  'gst-libav'
  'gst-plugins-base'
  'gst-plugins-good'
  'mpv'  # the binary links libmpv
  # dlopened at runtime by the tray icon, so makepkg cannot auto-detect it
  'libayatana-appindicator'
  'hicolor-icon-theme'
)
provides=("${_pkgname}=${pkgver}")
conflicts=("${_pkgname}" "${_pkgname}-git")
# The prebuilt binary has no debug info or sources, so skip the -debug package
options=('!debug')
# The release tarball holds the binary, launcher, desktop entry, metainfo, icons and license
source=("${_repo}/releases/download/v${pkgver}/${_pkgname}-${pkgver}-x86_64.tar.gz")
sha256sums=('98a0f55aaf8632af1f1d57515d71a096a9d262b8d7e0ecfa57a3454ab3b63262')

package() {
  cd "${srcdir}/${_pkgname}-${pkgver}-x86_64"

  # Binary in /usr/lib, thin launcher in /usr/bin; the NVIDIA Wayland fix lives in the binary.
  install -Dm755 "${_pkgname}" \
    "${pkgdir}/usr/lib/${_pkgname}/${_pkgname}"
  install -Dm755 "${_pkgname}.sh" \
    "${pkgdir}/usr/bin/${_pkgname}"

  # Desktop entry + AppStream metainfo.
  install -Dm644 "${_pkgname}.desktop" \
    "${pkgdir}/usr/share/applications/${_pkgname}.desktop"
  install -Dm644 "io.github.kappy7777.kappastream.metainfo.xml" \
    "${pkgdir}/usr/share/metainfo/io.github.kappy7777.kappastream.metainfo.xml"

  # Icons; the name matches the desktop file's Icon=.
  install -Dm644 "32x32.png" \
    "${pkgdir}/usr/share/icons/hicolor/32x32/apps/${_pkgname}.png"
  install -Dm644 "64x64.png" \
    "${pkgdir}/usr/share/icons/hicolor/64x64/apps/${_pkgname}.png"
  install -Dm644 "128x128.png" \
    "${pkgdir}/usr/share/icons/hicolor/128x128/apps/${_pkgname}.png"
  install -Dm644 "128x128@2x.png" \
    "${pkgdir}/usr/share/icons/hicolor/256x256/apps/${_pkgname}.png"
  install -Dm644 "icon.png" \
    "${pkgdir}/usr/share/icons/hicolor/512x512/apps/${_pkgname}.png"

  install -Dm644 "LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
