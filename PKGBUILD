# Maintainer: Ulises Jeremias <ulisescf.24@gmail.com>
pkgname=veasel-desktop-bin
pkgver=0.158.1.next.0
pkgrel=1
pkgdesc="Veasel Code Desktop application (Focus and World)"
arch=('x86_64')
url="https://veasel.dev"
license=('MIT')
options=('!debug' '!strip')
depends=('glib2' 'glibc' 'gtk3' 'hicolor-icon-theme' 'libsecret' 'libsoup3' 'webkit2gtk-4.1' 'xdg-utils')
optdepends=('libappindicator-gtk3: system tray support')
_tag="v${pkgver//.next./-next.}"
_release_version="${pkgver//.next./-next.}"
_deb_arch="x86_64"
noextract=("veasel-desktop-linux-${_deb_arch}.deb")
source=(
  "veasel-desktop-linux-${_deb_arch}.deb::https://github.com/veasel-labs/veasel/releases/download/${_tag}/veasel-desktop-${_release_version}-linux-${_deb_arch}.deb"
  "LICENSE::https://raw.githubusercontent.com/veasel-labs/veasel/${_tag}/LICENSE"
)
sha256sums=(
  '126d1dcc66598952f8de4e9ca86851f1d78c7adffad8f8553345bd4fc151d88d'
  'e150ff1e9cd21b388ec966f3d77ed4731e86e4731b17f127e879f72ff5b2e3d5'
)

package() {
  local payload="${srcdir}/veasel-desktop-payload"
  local deb="${srcdir}/veasel-desktop-linux-${_deb_arch}.deb"
  local data_member
  install -d "${payload}"
  data_member="$(ar t "${deb}" | grep -E '^data\.tar\.(zst|xz|gz)$' | head -n1 || true)"
  if [[ -z "${data_member}" ]]; then
    echo "Missing data.tar.{zst,xz,gz} member in ${deb}" >&2
    return 1
  fi
  ar p "${deb}" "${data_member}" | bsdtar -xf - -C "${payload}"

  if [[ -d "${payload}/opt/Veasel" ]]; then
    install -d "${pkgdir}/opt"
    cp -a "${payload}/opt/Veasel" "${pkgdir}/opt/Veasel"
    install -Dm644 "${payload}/usr/share/applications/veasel-desktop.desktop" \
      "${pkgdir}/usr/share/applications/veasel-desktop.desktop"
    install -Dm644 "${payload}/usr/share/icons/hicolor/512x512/apps/veasel-desktop.png" \
      "${pkgdir}/usr/share/icons/hicolor/512x512/apps/veasel-desktop.png"
  else
    install -Dm755 "${payload}/usr/bin/veasel-desktop" \
      "${pkgdir}/usr/bin/veasel-desktop"
    install -d "${pkgdir}/usr/share/veasel-desktop"
    cp -a "${payload}/usr/share/veasel-desktop/dist" \
      "${pkgdir}/usr/share/veasel-desktop/dist"
    install -Dm644 "${payload}/usr/share/applications/veasel-desktop.desktop" \
      "${pkgdir}/usr/share/applications/veasel-desktop.desktop"
    if [[ -f "${payload}/usr/share/icons/hicolor/256x256/apps/icon.png" ]]; then
      install -Dm644 "${payload}/usr/share/icons/hicolor/256x256/apps/icon.png" \
        "${pkgdir}/usr/share/icons/hicolor/256x256/apps/veasel-desktop.png"
      sed -i 's/^Icon=icon$/Icon=veasel-desktop/' \
        "${pkgdir}/usr/share/applications/veasel-desktop.desktop"
    elif [[ -f "${payload}/usr/share/icons/hicolor/512x512/apps/veasel-desktop.png" ]]; then
      install -Dm644 "${payload}/usr/share/icons/hicolor/512x512/apps/veasel-desktop.png" \
        "${pkgdir}/usr/share/icons/hicolor/512x512/apps/veasel-desktop.png"
    fi
  fi
  install -Dm644 "${srcdir}/LICENSE" \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
