# Maintainer: GearHead87 <57955583+GearHead87@users.noreply.github.com>
#
# Kept in https://github.com/GearHead87/Nitid (packaging/arch/aur/nitid-bin); the release workflow fills in the
# version and checksum (packaging/arch/aur/update.sh) and publishes it to the AUR.
#
# The release tarball from GitHub, unchanged, in /opt/nitid: the same files every Nitid release is tested with
# (FFmpeg, SDL3, Qt, libass, SoundTouch bundled). Built from source instead: nitid (libnitid, nitid, nitid-qt,
# nitid-cli).

pkgname=nitid-bin
pkgver=0.12.1
pkgrel=1
pkgdesc='Video player that sharpens and smooths video on NVIDIA RTX: AI upscaling, frame generation, DLSS (prebuilt: nitid, nitid-qt, nitid-cli)'
arch=(x86_64)
url='https://github.com/GearHead87/Nitid'
license=(MIT LGPL-2.1-or-later LGPL-3.0-only LicenseRef-NVIDIA-RTX-SDK)  # Nitid; bundled FFmpeg, Qt ...; DLSS SDK
# What the tarball takes from the system (packaging/linux/check-deps.sh); the rest is bundled
depends=(nvidia-utils vulkan-icd-loader glibc libgcc libstdc++ bash zlib fontconfig freetype2 libxkbcommon wayland
         libxcb xcb-util-cursor xcb-util-image xcb-util-keysyms xcb-util-renderutil xcb-util-wm libxkbcommon-x11 libx11
         hicolor-icon-theme nitid-vfx-runtime)
optdepends=('nitid-dlss-runtime: DLSS upscaling and DLSS frame generation'
            'v4l2loopback-dkms: the virtual camera (Nitid as a webcam)'
            'v4l2loopback-utils: add a "Nitid Camera" device without reloading the driver'
            'polkit: password prompt to set up the virtual camera'
            'xdg-desktop-portal: enhancing a screen or window (screen capture)'
            'steam: DLSS 5 (runs under Proton)')
provides=("nitid=$pkgver" "nitid-qt=$pkgver" "nitid-cli=$pkgver")
conflicts=(libnitid nitid nitid-qt nitid-cli)
options=(!strip !debug)  # the libraries stay exactly as released and tested
source=("https://github.com/GearHead87/Nitid/releases/download/v$pkgver/nitid-$pkgver-linux-x86_64.tar.gz")
sha256sums=('2dc83c5cf42c3666d0b6e7837bdd5580687f204630bea75b9d4f86d2f5ac2d4a')

package() {
  local top="nitid-$pkgver-linux-x86_64"
  install -d "$pkgdir/opt/nitid" "$pkgdir/usr/bin"
  cp -a "$top/." "$pkgdir/opt/nitid/"

  # The programs on PATH (they find /opt/nitid/lib through RPATH $ORIGIN/../lib, which follows the link)
  local b
  for b in "$pkgdir"/opt/nitid/bin/*; do
    [ "${b##*/}" = qt.conf ] && continue
    ln -s "/opt/nitid/bin/${b##*/}" "$pkgdir/usr/bin/${b##*/}"
  done

  # App menu entries and icons
  install -Dm644 -t "$pkgdir/usr/share/applications" "$top"/share/applications/*.desktop
  if [ -d "$top/share/icons" ]; then
    cp -a "$top/share/icons" "$pkgdir/usr/share/"
  fi

  # Licenses: Nitid's (MIT) and the bundled libraries' (THIRD-PARTY-NOTICES.md lists them)
  install -d "$pkgdir/usr/share/licenses/$pkgname"
  ln -s /opt/nitid/share/doc/nitid/LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  ln -s /opt/nitid/share/doc/nitid/THIRD-PARTY-NOTICES.md "$pkgdir/usr/share/licenses/$pkgname/THIRD-PARTY-NOTICES.md"
  ln -s /opt/nitid/share/doc/nitid/licenses "$pkgdir/usr/share/licenses/$pkgname/licenses"
}
