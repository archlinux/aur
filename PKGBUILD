# Maintainer: Iewnfod <iewnfoddd@outlook.com>
#
# This file is a TEMPLATE rendered by .github/workflows/aur.yml before being
# pushed to AUR. The 0.2.31 1 6240774066098f4d429ddbdc0c07b63af21b709e3d579b28187636e26e69d17f placeholders are
# substituted by envsubst at publish time; every other $var (${pkgver}, $url,
# ${srcdir}, ${pkgdir}) is left for makepkg. Do NOT edit the rendered values
# by hand on AUR — change this file and re-run the workflow instead.
#
# Local sanity check (does NOT download the .deb — the checksum is a
# placeholder until rendered):
#   namcap .aur/PKGBUILD
#
# This is a -bin package: it downloads the upstream .deb that electron-builder
# publishes on https://github.com/Pal-AI-Lab/Coopanion/releases and
# repackages its payload for pacman. Arch users get the same /opt/Coopanion
# tree that the Debian package installs.

pkgname=coopanion-bin
pkgver=0.2.31
pkgrel=1
pkgdesc="An AI companion pet on your desktop (Electron app, repackaged from the official .deb)"
arch=('x86_64')
url="https://github.com/Pal-AI-Lab/Coopanion"
license=('AGPL-3.0-or-later')

# The .deb's Debian Depends, mapped one by one to Arch package names:
#   libgtk-3-0 -> gtk3          libnotify4 -> libnotify
#   libnss3 -> nss              libxss1 -> libxss
#   libxtst6 -> libxtst         xdg-utils -> xdg-utils
#   libatspi2.0-0 -> at-spi2-core   libuuid1 -> util-linux-libs
#   libsecret-1-0 -> libsecret  libasound2 -> alsa-lib
#   xdotool -> xdotool          zenity -> zenity
# libxss, libxtst, libnotify and libsecret are dlopen()ed by Electron at run
# time, so they never show up in ldd output but must not be dropped.
depends=(
  'gtk3'
  'libnotify'
  'nss'
  'libxss'
  'libxtst'
  'xdg-utils'
  'at-spi2-core'
  'util-linux-libs'
  'libsecret'
  'alsa-lib'
  'xdotool'
  'zenity'
)
# Debian Recommends: libappindicator3-1 (tray icon). Arch ships no such
# package in the official repos; the AUR one is libappindicator-gtk3.
optdepends=('libappindicator-gtk3: system tray icon')
provides=('coopanion')
conflicts=('coopanion')

# !strip:     the Electron binaries are already stripped upstream
# !debug:     no separate -debug package for a prebuilt binary
# !emptydirs: keep any empty directories the payload ships
options=('!strip' '!debug' '!emptydirs')
install=coopanion.install

# `local-name::url` pins the on-disk filename so package() does not depend on
# the asset name (they match today, but only the left side is ours).
source=("Coopanion-${pkgver}-linux-x64.deb::${url}/releases/download/v${pkgver}/Coopanion-${pkgver}-linux-x64.deb")
sha256sums=('6240774066098f4d429ddbdc0c07b63af21b709e3d579b28187636e26e69d17f')
# A .deb is an ar(1) archive, not a tarball — keep makepkg from auto-extracting.
noextract=("Coopanion-${pkgver}-linux-x64.deb")

package() {
  cd "${srcdir}"

  # Stream the data.tar.* member (the filesystem tree) out of the .deb and
  # unpack it into $pkgdir. control.tar.* (postinst/postrm) is not carried
  # over; what they do on Arch lives in coopanion.install.
  bsdtar -xOf "Coopanion-${pkgver}-linux-x64.deb" 'data.tar.*' | bsdtar -xf - -C "${pkgdir}"

  # postinst creates /usr/bin/coopanion via update-alternatives or ln -sf.
  # Declare it as a package file instead, so pacman owns and removes it.
  install -d "${pkgdir}/usr/bin"
  ln -sf /opt/Coopanion/coopanion "${pkgdir}/usr/bin/coopanion"
}
