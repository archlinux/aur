# Maintainer: Takase <takase1121 at proton dot me>
# Contributor: Koolaid <hasoy678 at gmail dot com>
# Based on metrolist-desktop-bin (https://aur.archlinux.org/packages/metrolist-desktop-bin)


pkgname=metrolist-desktop-nightly-bin
epoch=1
pkgver=14.2.0.r248.g73aa21a
pkgrel=2
pkgdesc="YouTube Music client for desktop (Nightly)"
arch=('x86_64')
url="https://github.com/MetrolistGroup/Metrolist"
license=('GPL-3.0-or-later')
depends=(
  'alsa-lib'
  'bash'
  'freetype2'
  'glibc'
  'hicolor-icon-theme'
  'libx11'
  'libxext'
  'libxi'
  'libxrender'
  'libxtst'
  'zlib-ng-compat'
)
optdepends=(
  'gtk3: YouTube login'
  'webkit2gtk-4.1: YouTube login'
)
options=('!strip' '!debug')
_appimage="${pkgname}-${pkgver}.AppImage"
noextract=("${_appimage}")
source=(
  "${_appimage}::${url}/releases/download/nightly/Metrolist-Desktop-linux-x64.AppImage"
  'LICENSE'
)
sha256sums=('SKIP'
            '3972dc9744f6499f0f9b2dbf76696f2ae7ad8af9b23dde66d6af86c9dfb36986')


prepare() {
  chmod +x "${_appimage}"
  ./"${_appimage}" --appimage-extract

  sed -i \
    -e 's/^Name=.*/Name=Metrolist (nightly)/' \
    -e 's/^Exec=.*/Exec=metrolist-nightly %u/' \
    -e 's/^Icon=.*/Icon=metrolist-nightly/' \
    -e 's/^StartupWMClass=.*/StartupWMClass=com.metrolist.desktop.nightly/' \
    squashfs-root/usr/share/applications/com.metrolist.desktop.desktop

  # GTK uses the executable name as the Wayland app ID, which must match the desktop file name
  mv squashfs-root/lib/native/{Metrolist,com.metrolist.desktop.nightly}
  sed -i 's|/lib/native/Metrolist"|/lib/native/com.metrolist.desktop.nightly"|g' squashfs-root/bin/Metrolist

  chmod -R u+rwX,go+rX squashfs-root
  rm -f squashfs-root/{AppRun,.DirIcon,resources}
}

package() {
  install -dm755 "$pkgdir/opt/${pkgname}"
  cp -a squashfs-root/bin squashfs-root/lib "$pkgdir/opt/${pkgname}/"
  install -dm755 "$pkgdir/usr/bin"
  ln -s "/opt/${pkgname}/bin/Metrolist" "$pkgdir/usr/bin/metrolist-nightly"
  install -Dm644 squashfs-root/usr/share/applications/com.metrolist.desktop.desktop \
    "$pkgdir/usr/share/applications/com.metrolist.desktop.nightly.desktop"
  install -Dm644 "$srcdir/LICENSE" \
    "$pkgdir/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 squashfs-root/Metrolist.png \
    "$pkgdir/usr/share/icons/hicolor/512x512/apps/metrolist-nightly.png"
}
