# Maintainer: Danilo Luvizotto <danilo.luvizotto@gmail.com>

_pkgname=lightning-matrix
pkgname=${_pkgname}-appimage
pkgver=0.11.2
pkgrel=1
pkgdesc='Native Qt 6 Matrix desktop client using the official Rust Matrix SDK (prebuilt AppImage)'
arch=('x86_64')
url='https://github.com/lightning-matrix/lightning'
license=('GPL-3.0-or-later')
depends=('fuse2' 'hicolor-icon-theme' 'zlib')
provides=("${_pkgname}=${pkgver}")
conflicts=("${_pkgname}")
options=('!strip' '!debug')

_appimage="Lightning-${pkgver}-${CARCH}.AppImage"
_sumfile="SHA256SUMS-${pkgver}"
_release_url="https://github.com/lightning-matrix/lightning/releases/download/v${pkgver}"

source_x86_64=(
  "${_appimage}::${_release_url}/${_appimage}"
  "${_sumfile}::${_release_url}/SHA256SUMS"
)
noextract=("${_appimage}")

sha256sums_x86_64=('cb227a891ebc83455baf19bd22d50cb4d5bc2ea6c0fd1d2bfc6b137fa3229f78'
                   '3a045f38b3648e93dcb47aafc1fe594965808b44ed1ae663de74813af24231ff')

prepare() {
  local expected

  expected="$(awk -v f="${_appimage}" '
    $2 == f || $2 == "*" f { print $1; exit }
  ' "${_sumfile}")"

  if [[ ! ${expected} =~ ^[[:xdigit:]]{64}$ ]]; then
    printf 'ERROR: Could not find a valid SHA-256 for %s in %s\n' \
      "${_appimage}" "${_sumfile}" >&2
    return 1
  fi

  printf '%s  %s\n' "${expected}" "${_appimage}" | sha256sum -c -

  chmod +x "${_appimage}"
  rm -rf squashfs-root
  "./${_appimage}" --appimage-extract >/dev/null
}

package() {
  install -Dm755 "${_appimage}" \
    "${pkgdir}/opt/${pkgname}/Lightning.AppImage"

  install -dm755 "${pkgdir}/usr/bin"
  ln -s "/opt/${pkgname}/Lightning.AppImage" \
    "${pkgdir}/usr/bin/lightning"
  ln -s "/opt/${pkgname}/Lightning.AppImage" \
    "${pkgdir}/usr/bin/lightning-matrix"

  # Use the upstream desktop metadata, but point Exec at the AUR wrapper name
  # rather than the generic internal binary name `matrix-client`.
  install -Dm644 /dev/stdin \
    "${pkgdir}/usr/share/applications/lightning.desktop" <<'DESKTOP'
[Desktop Entry]
Type=Application
Name=Lightning
GenericName=Matrix Client
Comment=Native Qt Matrix chat client
Exec=env LD_PRELOAD=/usr/lib/libwayland-client.so.0 /opt/lightning-matrix-appimage/Lightning.AppImage
Icon=lightning
Terminal=false
Categories=Network;Chat;InstantMessaging;
Keywords=Matrix;Chat;Messaging;
StartupNotify=true
StartupWMClass=matrix-client
DESKTOP

  # AppImages normally expose their application icon at the root. Fall back to
  # an icon shipped under usr/share if the release layout changes.
  local icon=''
  for candidate in \
    squashfs-root/lightning.svg \
    squashfs-root/lightning.png \
    squashfs-root/usr/share/icons/hicolor/scalable/apps/lightning.svg \
    squashfs-root/usr/share/pixmaps/lightning.png; do
    if [[ -f ${candidate} ]]; then
      icon=${candidate}
      break
    fi
  done

  if [[ -z ${icon} ]]; then
    icon="$(find squashfs-root -type f \
      \( -iname 'lightning.svg' -o -iname 'lightning.png' \) \
      -print -quit)"
  fi

  if [[ -n ${icon} ]]; then
    case ${icon##*.} in
      svg)
        install -Dm644 "${icon}" \
          "${pkgdir}/usr/share/icons/hicolor/scalable/apps/lightning.svg"
        ;;
      png)
        install -Dm644 "${icon}" \
          "${pkgdir}/usr/share/pixmaps/lightning.png"
        ;;
    esac
  else
    printf 'WARNING: upstream AppImage contains no Lightning icon\n' >&2
  fi
}
