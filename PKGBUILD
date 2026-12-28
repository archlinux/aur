# Maintainer: Denis A. Altoé Falqueto
#
# Repackages the prebuilt Linux executable published by the GitLab CI (the release's Package
# Registry), without compiling anything. The binary is built on Ubuntu 22.04 (glibc 2.35) and
# runs on Arch.
pkgname=projetor-missa-bin
pkgver=1.8.0
pkgrel=1
pkgdesc="Projects Catholic Mass slides (ODP/PPTX song files) from a .missa file, with a visual editor (Portuguese UI)"
arch=('x86_64')
url="https://gitlab.com/denisfalqueto/projetor-missa"
license=('MIT')
# Linked by the executable (ldd) and loaded at runtime by winit/glow (X11, Wayland, OpenGL).
depends=('glibc' 'gcc-libs' 'libxcb' 'libx11' 'libxcursor' 'libxrandr' 'libxi'
         'libxkbcommon' 'libxkbcommon-x11' 'wayland' 'libglvnd' 'dbus'
         'hicolor-icon-theme'
         # Converts the ODP/PPTX files to PDF (soffice): nothing can be projected without it.
         # Both libreoffice-fresh and libreoffice-still provide 'libreoffice'.
         'libreoffice')
optdepends=('xdg-desktop-portal: open and save file dialogs'
            'xdg-utils: "Abrir no Impress" (open in Impress) button in the editor')
provides=('projetor-missa')
conflicts=('projetor-missa')
options=('!strip' '!debug')
_packages="https://gitlab.com/api/v4/projects/denisfalqueto%2Fprojetor-missa/packages/generic/projetor-missa/v${pkgver}"
source=("projetor-missa-linux-x86_64-${pkgver}.tar.gz::${_packages}/projetor-missa-linux-x86_64.tar.gz"
        # Same launchers and .missa file type as packaging/instalar.sh, but system-wide.
        # The app's interface is in Portuguese, so the launchers keep a pt_BR translation.
        'projetor-missa.desktop'
        'projetor-missa-editor.desktop'
        'projetor-missa.xml')
# Refresh with `updpkgsums` after publishing a new version.
sha256sums=('7135695c2b947f5ef97e27f09b41299141a960c6c6ce5d6fde8bc478c6c8a333'
            'db0eecc4b5152b2b1073170354c69b9ad504f3c573ac41f5d48d5d854e79ddbf'
            '6d341c1fc6642783bda9847b270e24c7c995560c7dc96e53704103e89963eacc'
            '61ec235ad9c3f4443b2f069f56e813b4574001d0b1925d1dc7ff934a38e1122d')

package() {
  cd "${srcdir}/projetor-missa"

  install -Dm755 projetor-missa "${pkgdir}/usr/bin/projetor-missa"

  install -Dm644 README.md "${pkgdir}/usr/share/doc/projetor-missa/README.md"
  if [ -d docs ]; then
    cp -r docs "${pkgdir}/usr/share/doc/projetor-missa/"
    chmod -R u=rwX,go=rX "${pkgdir}/usr/share/doc/projetor-missa/docs"
  fi
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 icone.svg \
    "${pkgdir}/usr/share/icons/hicolor/scalable/apps/projetor-missa.svg"

  # The pacman hooks update the MIME database, the desktop database and the icon cache.
  install -Dm644 -t "${pkgdir}/usr/share/applications" \
    "${srcdir}/projetor-missa.desktop" "${srcdir}/projetor-missa-editor.desktop"
  install -Dm644 "${srcdir}/projetor-missa.xml" "${pkgdir}/usr/share/mime/packages/projetor-missa.xml"
}
