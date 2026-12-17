# Maintainer: Denis A. ALtoe Falqueto <denisfalqueto@gmail.com>

# Repackages official .deb for amd64 from release on GitHub.
#
# The .deb package was compiled against wxWidgets 3.2 (symbols WXU_3.2), but
# Arch is currently in wxWidgets 3.4. That's why this package embeds wx 3.2
# from Ubuntu 24.04 (noble) in /usr/lib/grandorgue-bin, without messing with
# system libraries. This PKGBUILD also ajusts RPATH from binaries to find them.

pkgname=grandorgue-bin
_pkgver=3.17.3
_pkgrel=1
_wxver=3.2.4+dfsg-4build1
pkgver=${_pkgver}.${_pkgrel}
pkgrel=1
pkgdesc="Virtual pipe organ software (official binary from GitHub)"
arch=('x86_64')
url="https://github.com/GrandOrgue/grandorgue"
license=('GPL-2.0-or-later' 'LicenseRef-wxWindows')
depends=(
  # GrandOrgue
  'alsa-lib' 'curl' 'fftw' 'glibc' 'libgcc' 'libstdc++' 'wavpack' 'zlib' 'zstd'
  'libjack.so'                    # pipewire-jack ou jack2
  # wxWidgets 3.2 embedded (Ubuntu)
  'gtk3' 'glib2' 'pango' 'cairo' 'gdk-pixbuf2' 'fontconfig' 'libx11' 'libsm'
  'libxkbcommon' 'libxtst' 'libnotify' 'libpng' 'libjpeg-turbo' 'libtiff'
  'pcre2' 'xz'
  'hicolor-icon-theme'
)
makedepends=('patchelf')
provides=("grandorgue=${pkgver}")
conflicts=('grandorgue' 'grandorgue-git')
options=('!strip' '!debug')
_deb="grandorgue_${_pkgver}-${_pkgrel}_amd64.deb"
_wxbase="libwxbase3.2-1t64_${_wxver}_amd64.deb"
_wxgtk="libwxgtk3.2-1t64_${_wxver}_amd64.deb"
_ubuntu="http://archive.ubuntu.com/ubuntu/pool/universe/w/wxwidgets3.2"
source=("https://github.com/GrandOrgue/grandorgue/releases/download/${_pkgver}-${_pkgrel}/${_deb}"
        "${_ubuntu}/${_wxbase}"
        "${_ubuntu}/${_wxgtk}")
noextract=("${_deb}" "${_wxbase}" "${_wxgtk}")
sha256sums=('0918d0b57d7a64420b467da3f3cd0c10eaa3d4d4a57715738e4c1a9e079d549e'
            '8471b3d93c74fa46fe6144ecbb4adfd5743134116dad8457c622ed72e2b99399'
            '2376d3d3bc4c41f5cf10a75492f4e88d5e97b3448504da790d7ce6e6e05487c8')

_extract_deb() { # $1 = .deb, $2 = destiny
  local tmp="${srcdir}/_tmp_${1%%_*}"
  rm -rf "$tmp" "$2"
  mkdir -p "$tmp" "$2"
  bsdtar -xf "${srcdir}/$1" -C "$tmp"
  bsdtar -xf "$tmp"/data.tar.* -C "$2"
}

prepare() {
  _extract_deb "${_deb}" go
  _extract_deb "${_wxbase}" wxbase
  _extract_deb "${_wxgtk}" wxgtk
}

package() {
  cp -a "${srcdir}/go/." "${pkgdir}/"
  find "${pkgdir}" -type d -exec chmod 755 {} +

  # Left over from .deb: debug symbols, static cpptrace and headers
  find "${pkgdir}" -name '*.dbg' -delete
  rm -rf "${pkgdir}/usr/include" "${pkgdir}/usr/lib/cmake" "${pkgdir}/usr/lib/pkgconfig"
  rm -f "${pkgdir}"/usr/lib/*.a

  # private wxWidgets 3.2
  local wxdir="${pkgdir}/usr/lib/${pkgname}"
  install -d "${wxdir}"
  local lib
  for lib in libwx_baseu-3.2 libwx_gtk3u_core-3.2 libwx_gtk3u_html-3.2; do
    cp -a "${srcdir}"/wx*/usr/lib/x86_64-linux-gnu/${lib}.so.0* "${wxdir}/"
  done
  for lib in "${wxdir}"/*.so.0.*; do
    chmod 755 "$lib"
    patchelf --set-rpath '$ORIGIN' "$lib"
  done

  # Binaries and libs from GrandOrgue will warch also in /usr/lib/grandorgue-bin
  local f
  for f in "${pkgdir}"/usr/bin/GrandOrgue*; do
    patchelf --force-rpath --set-rpath "\$ORIGIN/../lib:\$ORIGIN/../lib/${pkgname}" "$f"
  done
  for f in "${pkgdir}"/usr/lib/libGrandOrgue*.so.*; do
    [[ -L "$f" ]] && continue
    patchelf --force-rpath --set-rpath "\$ORIGIN:\$ORIGIN/${pkgname}" "$f"
  done

  install -Dm644 "${srcdir}/wxbase/usr/share/doc/libwxbase3.2-1t64/copyright" \
    "${pkgdir}/usr/share/licenses/${pkgname}/wxWidgets-copyright"
}
