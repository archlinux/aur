# Maintainer: Abdalrahman Shaban <abdalrahmanshaban52@gmail.com>

pkgname=openmarket-bin
pkgver=0.1.11
pkgrel=2
pkgdesc='Charts, indicators, drawings, orders and an agent for many markets in one window'
arch=('x86_64')
url='https://openmarket.xyz/'
license=('LicenseRef-Proprietary')

# Runtime libraries required by the official Electron AppImage.
depends=(
  'alsa-lib'
  'atk'
  'at-spi2-core'
  'cairo'
  'cups'
  'dbus'
  'fuse2'
  'gtk3'
  'libx11'
  'libxcb'
  'libxcomposite'
  'libxdamage'
  'libxext'
  'libxfixes'
  'libxkbcommon'
  'libxrandr'
  'libxss'
  'mesa'
  'nss'
  'pango'
  'systemd-libs'
)
optdepends=(
  'libsecret: desktop keyring integration, when supported by the application'
  'xdg-utils: opening external links with the default desktop applications'
)
provides=('openmarket')
conflicts=('openmarket')

_appimage="OpenMarket-${pkgver}-linux-x86_64.AppImage"
source=("${_appimage}::https://assets.openmarket.xyz/desktop/stable/${_appimage}")
sha256sums=('dff9c247663ba21f318eda2ac6efe3c7120ca3473698ed513c8f52926afcd8c5')

# Do not strip an AppImage: it is an ELF runtime with a SquashFS filesystem appended.
options=('!strip')

package() {
  local appimage="${srcdir}/${_appimage}"
  local appdir="${srcdir}/squashfs-root"
  local desktop_file icon_name icon_path icon_ext icon_rel icon_size
  local icon_installed_in_hicolor=0

  install -Dm755 "${appimage}" "${pkgdir}/opt/openmarket/OpenMarket.AppImage"

  # AppImages downloaded by makepkg may not have the executable bit set.
  # Set it before using the runtime's built-in extractor. This does not mount
  # the image and therefore does not require FUSE at build time.
  chmod 755 "${appimage}"
  rm -rf "${appdir}"
  if ! (cd "${srcdir}" && "./${_appimage}" --appimage-extract >/dev/null); then
    error 'Could not extract the AppImage to obtain its desktop icon.'
    return 1
  fi

  # Read the icon name from the AppImage's own desktop entry instead of
  # assuming that the icon file is named "openmarket".
  desktop_file="$(find "${appdir}" -type f -name '*.desktop' -print -quit)"
  if [[ -n "${desktop_file}" ]]; then
    icon_name="$(sed -n 's/^Icon=//p' "${desktop_file}" | head -n1)"
  fi
  icon_name="${icon_name##*/}"
  icon_name="${icon_name%.*}"

  # Prefer the exact icon referenced by the embedded desktop entry. Select
  # the largest matching asset when the AppImage ships several resolutions.
  if [[ -n "${icon_name}" ]]; then
    icon_path="$(find "${appdir}" -type f \( \
      -iname "${icon_name}.png" -o \
      -iname "${icon_name}.svg" -o \
      -iname "${icon_name}.xpm" \
      \) -print | sort -V | tail -n1)"
  fi

  # Fall back to the AppImage's directory icon, then to an OpenMarket-named icon.
  if [[ -z "${icon_path}" && -e "${appdir}/.DirIcon" ]]; then
    icon_path="$(readlink -f "${appdir}/.DirIcon")"
  fi
  if [[ -z "${icon_path}" ]]; then
    icon_path="$(find "${appdir}" -type f \( \
      -iname '*openmarket*.png' -o \
      -iname '*openmarket*.svg' -o \
      -iname '*openmarket*.xpm' \
      \) -print | sort -V | tail -n1)"
  fi

  if [[ -z "${icon_path}" || ! -f "${icon_path}" ]]; then
    error 'No application icon was found inside the OpenMarket AppImage.'
    return 1
  fi

  icon_ext="${icon_path##*.}"
  icon_ext="${icon_ext,,}"

  # Preserve every matching hicolor resolution supplied by the AppImage.
  # This lets GNOME, KDE Plasma and other launchers choose a suitable size.
  if [[ -n "${icon_name}" ]]; then
    while IFS= read -r icon_path_variant; do
      [[ -f "${icon_path_variant}" ]] || continue
      icon_rel="${icon_path_variant#"${appdir}/"}"
      if [[ "${icon_rel}" =~ usr/share/icons/hicolor/([^/]+)/apps/ ]]; then
        icon_size="${BASH_REMATCH[1]}"
        icon_ext="${icon_path_variant##*.}"
        icon_ext="${icon_ext,,}"
        install -Dm644 "${icon_path_variant}" \
          "${pkgdir}/usr/share/icons/hicolor/${icon_size}/apps/openmarket.${icon_ext}"
        icon_installed_in_hicolor=1
      fi
    done < <(find "${appdir}" -type f \( \
      -iname "${icon_name}.png" -o \
      -iname "${icon_name}.svg" -o \
      -iname "${icon_name}.xpm" \
      \) -print)
  fi

  # Install a stable, theme-independent pixmaps copy as a fallback.
  icon_ext="${icon_path##*.}"
  icon_ext="${icon_ext,,}"
  install -Dm644 "${icon_path}" \
    "${pkgdir}/usr/share/pixmaps/openmarket.${icon_ext}"

  # A single PNG/SVG is still registered in hicolor when the AppImage does
  # not contain a conventional hicolor directory hierarchy.
  if (( ! icon_installed_in_hicolor )); then
    case "${icon_ext}" in
      png)
        install -Dm644 "${icon_path}" \
          "${pkgdir}/usr/share/icons/hicolor/256x256/apps/openmarket.png"
        ;;
      svg)
        install -Dm644 "${icon_path}" \
          "${pkgdir}/usr/share/icons/hicolor/scalable/apps/openmarket.svg"
        ;;
      xpm)
        install -Dm644 "${icon_path}" \
          "${pkgdir}/usr/share/icons/hicolor/48x48/apps/openmarket.xpm"
        ;;
      *)
        error "Unsupported application icon format: ${icon_ext}"
        return 1
        ;;
    esac
  fi

  install -d "${pkgdir}/usr/bin"
  cat > "${pkgdir}/usr/bin/openmarket" <<'LAUNCHER'
#!/usr/bin/env sh
unset ELECTRON_RUN_AS_NODE
exec /opt/openmarket/OpenMarket.AppImage --no-sandbox --ozone-platform-hint=auto "$@"
LAUNCHER
  chmod 755 "${pkgdir}/usr/bin/openmarket"

  install -d "${pkgdir}/usr/share/applications"
  cat > "${pkgdir}/usr/share/applications/openmarket.desktop" <<'DESKTOP'
[Desktop Entry]
Type=Application
Name=OpenMarket
Comment=Charts, indicators, drawings, orders and an agent for many markets in one window
Exec=openmarket %U
Icon=openmarket
Terminal=false
StartupWMClass=openmarket
MimeType=x-scheme-handler/openmarket;
Categories=Finance;Office;
Keywords=trading;markets;charts;stocks;crypto;futures;options;forex;
DESKTOP
}
