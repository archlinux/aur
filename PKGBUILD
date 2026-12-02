# Maintainer: AkitaOnRails
# Source of truth: packaging/aur/wsml-bin/PKGBUILD in https://github.com/akitaonrails/WSM-Linux
# (packaging/aur/publish.sh sets pkgver and the checksum on each release).
pkgname=wsml-bin
pkgver=0.3.0
pkgrel=1
pkgdesc="Subsystem for macOS on Linux: run Mac apps in their own Wayland windows (KVM + GPU-accelerated macOS VM)"
arch=('x86_64')
url="https://github.com/akitaonrails/WSM-Linux"
license=('LicenseRef-unknown')
depends=('fuse3' 'gtk3' 'webkit2gtk-4.1' 'libsoup3' 'glib2' 'pango' 'cairo' 'harfbuzz' 'gdk-pixbuf2' 'at-spi2-core' 'libepoxy' 'libx11' 'wayland' 'libxkbcommon' 'vulkan-icd-loader' 'mesa' 'libpulse' 'libpipewire' 'alsa-lib' 'libpng' 'libjpeg-turbo' 'pixman' 'gnutls' 'libslirp' 'dtc' 'libusb' 'libcacard' 'spice' 'libseccomp' 'libbpf' 'libelf' 'libsasl' 'lzo' 'zstd' 'zlib' 'bzip2' 'ncurses' 'curl' 'keyutils' 'pam' 'systemd-libs')
provides=('wsml')
conflicts=('wsml')
options=('!strip' '!debug')
_appimage="WSML-${pkgver}-x86_64.AppImage"
source=("${_appimage}::${url}/releases/download/v${pkgver}/WSML-x86_64.AppImage")
noextract=("${_appimage}")
sha256sums=('d4e1d8a993275c68462ca624b9f2946ac32c8f731facf3729e5543487b897b46')

prepare() {
  chmod +x "${_appimage}"
  rm -rf squashfs-root
  "./${_appimage}" --appimage-extract wsml.png >/dev/null
}

package() {
  install -Dm755 "${_appimage}" "${pkgdir}/opt/wsml/WSML-x86_64.AppImage"

  # Running the AppImage itself (not an extracted copy) keeps $APPIMAGE pointing at a stable path,
  # which the launchers WSML writes for Mac apps rely on. WSML_PACKAGE tells WSML pacman owns it.
  install -Dm755 /dev/stdin "${pkgdir}/usr/bin/wsml" <<'WRAP'
#!/bin/sh
export WSML_PACKAGE=wsml-bin
exec /opt/wsml/WSML-x86_64.AppImage "$@"
WRAP

  install -Dm644 /dev/stdin "${pkgdir}/usr/share/applications/wsml.desktop" <<'DESKTOP'
[Desktop Entry]
Type=Application
Name=WSML
GenericName=Subsystem for macOS on Linux
Comment=Run macOS apps in their own windows on Linux
Exec=wsml
Icon=wsml
Terminal=false
Categories=System;Emulator;
StartupWMClass=wsml
DESKTOP

  install -Dm644 squashfs-root/wsml.png "${pkgdir}/usr/share/icons/hicolor/256x256/apps/wsml.png"
}
