# Maintainer: Luke Bubar <luke@coldmail.xyz>
# Prebuilt Linux release package for InventCraft.

pkgname=inventcraft-bin
pkgver=0.5.9
pkgrel=2
pkgdesc='Parametric CAD for design and metal fabrication; familiar for Autodesk Inventor users'
arch=('x86_64' 'aarch64')
url='https://github.com/Artis-98/inventcraft'
license=('MIT')

provides=('inventcraft')
conflicts=('inventcraft')

# The upstream Linux build bundles Python, PySide6/Qt, NumPy and
# OpenCASCADE. These are host libraries needed by its X11/OpenGL viewport,
# plus the tools used by the desktop/MIME registration hooks below.
# Package names follow Arch Linux (not the Debian library package names).
depends=(
  'dbus'
  'desktop-file-utils'
  'fontconfig'
  'gcc-libs'
  'glibc'
  'libglvnd'
  'libsm'
  'libxi'
  'libx11'
  'libxcb'
  'libxkbcommon'
  'libxkbcommon-x11'
  'mesa'
  'shared-mime-info'
  'ttf-dejavu'
  'xcb-util-cursor'
  'xcb-util-image'
  'xcb-util-keysyms'
  'xcb-util-renderutil'
  'xcb-util-wm'
)
optdepends=(
  'xorg-xwayland: run the X11-based 3D viewport from a Wayland session'
)

options=('!strip')

source_x86_64=(
  "InventCraft-${pkgver}-linux-x86_64.tar.gz::https://github.com/Artis-98/inventcraft/releases/download/v${pkgver}/InventCraft-${pkgver}-linux-x86_64.tar.gz"
)
sha256sums_x86_64=('9f2e2cbb85b556bf4a6a6a4edb2393e818eb1b24d650d16a6362cbdf2bb8b707')
sha256sums_aarch64=('74652db49e725632a880c3362cea29f420a7b28a5a0d63dea642b3553c40b5f9')

source_aarch64=(
  "InventCraft-${pkgver}-linux-aarch64.tar.gz::https://github.com/Artis-98/inventcraft/releases/download/v${pkgver}/InventCraft-${pkgver}-linux-aarch64.tar.gz"
)

package() {
  local appdir="${srcdir}/InventCraft"

  # Upstream's Linux tarball extracts into an InventCraft/ directory.
  if [[ ! -x "${appdir}/InventCraft" ]]; then
    error 'The release archive did not contain InventCraft/InventCraft; check the upstream archive layout.'
    return 1
  fi

  install -d -m755 "${pkgdir}/opt/inventcraft"
  cp -a "${appdir}/." "${pkgdir}/opt/inventcraft/"
  # The upstream helper is for per-user installs; pacman owns this copy.
  rm -f "${pkgdir}/opt/inventcraft/install.sh"

  # Launch from the package-managed installation under /opt.
  install -d -m755 "${pkgdir}/usr/bin"
  cat > "${pkgdir}/usr/bin/inventcraft" <<'LAUNCHER'
#!/bin/sh
exec /opt/inventcraft/InventCraft "$@"
LAUNCHER
  chmod 755 "${pkgdir}/usr/bin/inventcraft"

  install -Dm644 /dev/stdin "${pkgdir}/usr/share/applications/inventcraft.desktop" <<'DESKTOP'
[Desktop Entry]
Type=Application
Name=InventCraft
GenericName=Parametric CAD
Comment=Sketch, model, assemble and create engineering drawings
TryExec=inventcraft
Exec=inventcraft %F
Terminal=false
Categories=Graphics;3DGraphics;Science;Engineering;
MimeType=application/x-inventcraft-part;application/x-inventcraft-assembly;application/x-inventcraft-cam;application/x-inventcraft-drawing;
StartupNotify=true
DESKTOP

  install -Dm644 /dev/stdin "${pkgdir}/usr/share/mime/packages/inventcraft.xml" <<'MIME'
<?xml version="1.0" encoding="UTF-8"?>
<mime-info xmlns="http://www.freedesktop.org/standards/shared-mime-info">
  <mime-type type="application/x-inventcraft-part">
    <comment>InventCraft part</comment>
    <glob pattern="*.icpart"/>
    <glob pattern="*.pdat"/>
  </mime-type>
  <mime-type type="application/x-inventcraft-assembly">
    <comment>InventCraft assembly</comment>
    <glob pattern="*.icasm"/>
    <glob pattern="*.adat"/>
  </mime-type>
  <mime-type type="application/x-inventcraft-cam">
    <comment>InventCraft CAM sheet</comment>
    <glob pattern="*.iccam"/>
    <glob pattern="*.cdat"/>
  </mime-type>
  <mime-type type="application/x-inventcraft-drawing">
    <comment>InventCraft drawing</comment>
    <glob pattern="*.icdraw"/>
    <glob pattern="*.ddat"/>
  </mime-type>
</mime-info>
MIME
}

post_install() {
  update-mime-database /usr/share/mime >/dev/null 2>&1 || true
  update-desktop-database /usr/share/applications >/dev/null 2>&1 || true
}

post_upgrade() {
  post_install
}

post_remove() {
  update-mime-database /usr/share/mime >/dev/null 2>&1 || true
  update-desktop-database /usr/share/applications >/dev/null 2>&1 || true
}
