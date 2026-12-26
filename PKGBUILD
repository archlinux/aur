# Maintainer: Twooey Rhone twooey@rhone.dev

pkgname=quiver-launcher-bin
pkgver=4.4.1
pkgrel=1
pkgdesc='Launcher for downloading, installing, and running apps from GitHub and GitLab releases (prebuilt AppImage)'
arch=('x86_64')
url='https://github.com/QuiverLauncher/quiver-launcher'
license=('BUSL-1.1')
depends=('fuse2')
optdepends=(
  'flatpak: install and manage direct Flatpak release bundles'
  'wine: run Windows applications managed by Quiver'
  'steam: Steam/Proton integration and shortcuts'
)
provides=('quiver-launcher')
conflicts=('quiver-launcher')
options=('!strip' '!debug')
source=(
  "${pkgname}-${pkgver}.AppImage::https://github.com/QuiverLauncher/quiver-launcher/releases/download/v${pkgver}/QuiverLauncher_${pkgver}_amd64.AppImage"
  "LICENSE-${pkgver}::https://raw.githubusercontent.com/QuiverLauncher/quiver-launcher/v${pkgver}/LICENSE"
)
sha256sums=(
  '0b80d7f3b3ff894714b6a9349d86fadb5aaab0755c8365745d94f692552a11e3'
  '06321f3ed01ade57fe8c996bf02a03e801388ab85efe77dcf1bade516b3dfe3c'
)

prepare() {
  chmod +x "${srcdir}/${pkgname}-${pkgver}.AppImage"

  cd "${srcdir}"
  rm -rf squashfs-root AppDir
  "./${pkgname}-${pkgver}.AppImage" --appimage-extract >/dev/null
}

package() {
  install -Dm755 "${srcdir}/${pkgname}-${pkgver}.AppImage" \
    "${pkgdir}/opt/quiver-launcher/QuiverLauncher.AppImage"

  install -Dm644 "${srcdir}/LICENSE-${pkgver}" \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"

  install -dm755 "${pkgdir}/usr/bin"
  cat > "${pkgdir}/usr/bin/quiver-launcher" <<'WRAPPER'
#!/bin/sh
# Package updates are handled by pacman/AUR helpers, not Quiver's self-updater.
export QUIVER_SKIP_UPDATES=1
exec /opt/quiver-launcher/QuiverLauncher.AppImage "$@"
WRAPPER
  chmod 755 "${pkgdir}/usr/bin/quiver-launcher"

  install -dm755 "${pkgdir}/usr/share/applications"
  cat > "${pkgdir}/usr/share/applications/quiver-launcher.desktop" <<'DESKTOP'
[Desktop Entry]
Type=Application
Name=Quiver Launcher
Comment=Download, install, and run apps from GitHub and GitLab releases
Exec=quiver-launcher %u
Icon=quiver-launcher
Terminal=false
Categories=Game;
StartupNotify=true
StartupWMClass=quiver-launcher
MimeType=x-scheme-handler/quiverlauncher;
DESKTOP

  install -Dm644 "${srcdir}/squashfs-root/.DirIcon" "${pkgdir}/usr/share/pixmaps/quiver-launcher.png"
}
