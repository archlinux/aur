# Maintainer: braytac <https://github.com/braytac>
# Prebuilt package: the binary of the Arch Linux AppImage of each release.
pkgname=navicraft-bin
pkgver=0.4.2
pkgrel=1
pkgdesc="Lightweight native Navicat alternative for MySQL, MariaDB and PostgreSQL: SSH tunnels, dual panel, data transfer, SQL autocomplete (prebuilt)"
arch=('x86_64')
url="https://github.com/braytac/navicraft"
license=('MIT OR Apache-2.0')
depends=('gtk3' 'openssl' 'glib2' 'gcc-libs' 'glibc' 'libxkbcommon' 'libglvnd' 'hicolor-icon-theme')
optdepends=('openssh: SSH tunnels'
            'wayland: native Wayland windows')
provides=('navicraft')
conflicts=('navicraft')
options=('!strip' '!debug')
_appimage="navicraft-${pkgver}-x86_64-archlinux.AppImage"
source=("${_appimage}::${url}/releases/download/v${pkgver}/${_appimage}"
        "LICENSE-MIT::https://raw.githubusercontent.com/braytac/navicraft/v${pkgver}/LICENSE-MIT"
        "LICENSE-APACHE::https://raw.githubusercontent.com/braytac/navicraft/v${pkgver}/LICENSE-APACHE")
noextract=("${_appimage}")
sha256sums=('e59f9b6ebb55a34b46b8b06409a998ee7729494f56ac93f795a65dace3c7461b'
            '777b5f0c65bd9c289cb234e32857b594745d5c76d613034870aa05bd00d32622'
            '0d542e0c8804e39aa7f37eb00da5a762149dc682d7829451287e11b938e94594')

prepare() {
  chmod +x "${_appimage}"
  rm -rf squashfs-root
  # Unpacks the AppImage without running the program (no FUSE needed).
  ./"${_appimage}" --appimage-extract >/dev/null
}

package() {
  cd squashfs-root
  install -Dm755 usr/bin/navicraft "${pkgdir}/usr/bin/navicraft"
  install -Dm644 navicraft.desktop "${pkgdir}/usr/share/applications/navicraft.desktop"
  install -Dm644 navicraft.png "${pkgdir}/usr/share/icons/hicolor/256x256/apps/navicraft.png"
  install -Dm644 navicraft.svg "${pkgdir}/usr/share/icons/hicolor/scalable/apps/navicraft.svg"
  cd "${srcdir}"
  install -Dm644 LICENSE-MIT "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE-MIT"
  install -Dm644 LICENSE-APACHE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE-APACHE"
}
