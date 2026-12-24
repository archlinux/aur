# Maintainer: Myle <contact@myleapp.fr>
#
# Myle Desktop from the AppImage the CI publishes (`.github/workflows/desktop-linux.yml`), at
# the versioned address `make-manifest.sh` writes in the manifest: its binary, built against
# GTK 4 and libadwaita, runs on Arch's own (the AppImage's bundled libraries are not used). The
# AppImage is unpacked with unsquashfs, never run. Updated with `update-version.sh <X.Y.Z>`.
pkgname=myle-desktop-bin
pkgver=0.1.17
pkgrel=1
pkgdesc="Myle Desktop : dossiers liés au Drive, discussions et MyleAI de Myle, même hors ligne"
arch=('x86_64')
url="https://myleapp.fr"
license=('LicenseRef-Myle-Desktop')
# From `ldd` of the binary in archlinux:base-devel (its NEEDED libraries' packages); D-Bus
# (keychain, tray) is zbus in Rust, TLS is rustls, SQLite is bundled.
#
# The voice notes (`gtk::MediaFile`, AAC in an MP4) load at run time what `ldd` does not show:
# Arch's `gtk4` depends on gstreamer, gst-plugins-base-libs and gst-plugins-bad-libs (it is built
# with its GStreamer media module), but no plugin: playbin and the audio conversion are
# `gst-plugins-base`, the MP4 demuxer, `autoaudiosink` and the PulseAudio sink (PipeWire's pulse
# server answers it) `gst-plugins-good`, the AAC decoder `gst-libav`.
depends=('gtk4' 'libadwaita' 'glib2' 'cairo' 'graphene' 'libgcc' 'glibc' 'hicolor-icon-theme'
         'gst-plugins-base' 'gst-plugins-good' 'gst-libav')
makedepends=('squashfs-tools' 'binutils')
optdepends=('gnome-keyring: trousseau pour garder la session (ou KWallet sous KDE)'
            'xdg-desktop-portal: sélecteur de dossier et ouverture des liens du bureau (sinon ceux de GTK)')
provides=('myle-desktop')
conflicts=('myle-desktop')
options=('!strip' '!debug')
_appimage="Myle_Desktop-${pkgver}-${CARCH}.AppImage"
source=('LICENSE')
sha256sums=('bf08b524925911a1e5e5ab335048e4159382fbd8e8d5ebd2c44a00b876f2999e')
source_x86_64=("https://myle-desktop.cellar-c2.services.clever-cloud.com/linux/stable/Myle_Desktop-${pkgver}-x86_64.AppImage")
noextract=("Myle_Desktop-${pkgver}-x86_64.AppImage")
sha256sums_x86_64=('eca2d4e2ec3ef41a19bed5391ccc9ec5ca9f1323009611a50deaec5c128731f9')

prepare() {
  # An AppImage is an ELF runtime followed by a squashfs: the squashfs starts where the ELF's
  # section headers end.
  local shoff shentsize shnum
  shoff=$(readelf -h "${_appimage}" | awk -F: '/Start of section headers/ {print $2+0}')
  shentsize=$(readelf -h "${_appimage}" | awk -F: '/Size of section headers/ {print $2+0}')
  shnum=$(readelf -h "${_appimage}" | awk -F: '/Number of section headers/ {print $2+0}')
  rm -rf squashfs-root
  unsquashfs -q -n -o $((shoff + shentsize * shnum)) -d squashfs-root "${_appimage}" \
    usr/bin/myle-desktop usr/share/applications usr/share/metainfo usr/share/icons/hicolor
}

package() {
  cd squashfs-root/usr
  install -Dm755 bin/myle-desktop "${pkgdir}/usr/bin/myle-desktop"
  install -Dm644 share/applications/fr.myleapp.Desktop.desktop \
    "${pkgdir}/usr/share/applications/fr.myleapp.Desktop.desktop"
  install -Dm644 share/metainfo/fr.myleapp.Desktop.metainfo.xml \
    "${pkgdir}/usr/share/metainfo/fr.myleapp.Desktop.metainfo.xml"
  local icon
  while IFS= read -r -d '' icon; do
    install -Dm644 "${icon}" "${pkgdir}/usr/${icon}"
  done < <(find share/icons/hicolor -name 'fr.myleapp.Desktop*' -type f -print0)
  install -Dm644 "${srcdir}/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  # The packaging's marker: the app says « Mises à jour par pacman ou votre assistant AUR »
  # (`core/src/install.rs`).
  install -dm755 "${pkgdir}/usr/share/myle-desktop"
  printf 'aur\n' > "${pkgdir}/usr/share/myle-desktop/packaging"
}
