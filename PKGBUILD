# Maintainer: JasonLandbridge
# Packaging repository: https://github.com/JasonLandbridge/Arch-Linux-AUR-Packages-Updater/tree/main/omniroute-bin

pkgname=omniroute-bin
pkgver=3.8.56 # renovate: datasource=github-tags depName=diegosouzapw/OmniRoute versioning=semver-coerced extractVersion=^v?(?<version>.*)$
pkgrel=1
pkgdesc="OmniRoute desktop app (prebuilt AppImage)"
arch=('x86_64')
url="https://github.com/diegosouzapw/OmniRoute"
license=('MIT')
depends=('fuse2' 'hicolor-icon-theme' 'libx11' 'libxext' 'nss' 'glib2')
optdepends=('xdg-utils: open links/files with desktop defaults')
conflicts=('omniroute')
provides=('omniroute')
install="${pkgname}.install"
options=('!strip')

source=(
  "OmniRoute-${pkgver}.AppImage::https://github.com/diegosouzapw/OmniRoute/releases/download/v${pkgver}/OmniRoute-${pkgver}.AppImage"
  'omniroute.service'
  '.env.example'
)
sha256sums=('1a18d79f022e6eb1ac1dcc122ddc01623cc2d8a4acc35d499c7242526e39408b'
            '1f7b0f2be6e071841d639ed36ec7a1e0f7ea3d010e39c3015b9f5b603c9321a0'
            '003036fc05dd602fa7b0199b3e1a40b1145ac97d755c407b5045ac5695d830d3')

prepare() {
  chmod +x "${srcdir}/OmniRoute-${pkgver}.AppImage"
  "${srcdir}/OmniRoute-${pkgver}.AppImage" --appimage-extract >/dev/null
}

package() {
  install -Dm755 "${srcdir}/OmniRoute-${pkgver}.AppImage" "${pkgdir}/opt/${pkgname}/OmniRoute.AppImage"

  install -Dm755 /dev/stdin "${pkgdir}/usr/bin/omniroute" <<'EOF'
#!/usr/bin/env bash
exec /opt/omniroute-bin/OmniRoute.AppImage "$@"
EOF

  install -Dm644 "${srcdir}/omniroute.service" "${pkgdir}/usr/lib/systemd/user/omniroute.service"
  install -Dm644 "${srcdir}/.env.example" "${pkgdir}/usr/share/doc/${pkgname}/.env.example"

  if [[ -f "${srcdir}/squashfs-root/omniroute.desktop" ]]; then
    install -Dm644 "${srcdir}/squashfs-root/omniroute.desktop" "${pkgdir}/usr/share/applications/omniroute.desktop"
  elif [[ -f "${srcdir}/squashfs-root/OmniRoute.desktop" ]]; then
    install -Dm644 "${srcdir}/squashfs-root/OmniRoute.desktop" "${pkgdir}/usr/share/applications/omniroute.desktop"
  else
    install -Dm644 /dev/stdin "${pkgdir}/usr/share/applications/omniroute.desktop" <<'EOF'
[Desktop Entry]
Name=OmniRoute
Exec=omniroute
Icon=omniroute
Type=Application
Categories=Network;
Terminal=false
EOF
  fi

  if [[ -f "${srcdir}/squashfs-root/omniroute-desktop.png" ]]; then
    install -Dm644 "${srcdir}/squashfs-root/omniroute-desktop.png" "${pkgdir}/usr/share/pixmaps/omniroute.png"
  elif [[ -f "${srcdir}/squashfs-root/usr/share/icons/hicolor/512x512/apps/omniroute-desktop.png" ]]; then
    install -Dm644 "${srcdir}/squashfs-root/usr/share/icons/hicolor/512x512/apps/omniroute-desktop.png" "${pkgdir}/usr/share/icons/hicolor/512x512/apps/omniroute.png"
  fi
}
