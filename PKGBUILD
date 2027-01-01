# Maintainer: Neal Peng <vimlinux@proton.me>

pkgname=readaware-bin
_pkgname=ReadAware
pkgver=0.8.0
pkgrel=1
pkgdesc="Modern ebook reader and extensible reading agent, prebuilt binaries"
arch=('x86_64')
url="https://github.com/ahpxex/read-aware"
license=('AGPL-3.0-only')
depends=(
  'glibc'
  'libgcc'
  'gtk3'
  'webkit2gtk-4.1'
  'libsoup3'
  'gstreamer'
  'gst-plugins-base-libs'
  'xdg-utils'
  'shared-mime-info'
  'desktop-file-utils'
)
optdepends=(
  'libayatana-appindicator: system tray icon'
  'gst-plugins-good: audio and video playback'
)
provides=("${_pkgname,,}")
conflicts=("${_pkgname,,}")
options=('!strip' '!debug')
source=("${url}/releases/download/v${pkgver}/${_pkgname}-v${pkgver}-linux-x64.deb")
sha256sums=('c5c7587d29a1f4440ba294b5edda1400fe1d05d80eb4a7af95a6d99c424e19c6')

package() {
  local _deb="$srcdir/${_pkgname}-v${pkgver}-linux-x64.deb"
  local _work="$srcdir/_extract"

  mkdir -p "$_work/root"
  bsdtar -xf "$_deb" -C "$_work"
  bsdtar -xf "$_work/data.tar.gz" -C "$_work/root"

  install -Dm755 "$_work/root/usr/bin/read-aware-desktop" \
    "$pkgdir/usr/bin/read-aware-desktop"
  install -Dm755 "$_work/root/usr/bin/readaware-cli" \
    "$pkgdir/usr/bin/readaware-cli"

  install -Dm644 "$_work/root/usr/share/applications/ReadAware.desktop" \
    "$pkgdir/usr/share/applications/ReadAware.desktop"
  sed -i 's|^Exec=read-aware-desktop|Exec=/usr/bin/read-aware-desktop|' \
    "$pkgdir/usr/share/applications/ReadAware.desktop"

  install -Dm644 "$_work/root/usr/share/icons/hicolor/32x32/apps/read-aware-desktop.png" \
    "$pkgdir/usr/share/icons/hicolor/32x32/apps/read-aware-desktop.png"
  install -Dm644 "$_work/root/usr/share/icons/hicolor/128x128/apps/read-aware-desktop.png" \
    "$pkgdir/usr/share/icons/hicolor/128x128/apps/read-aware-desktop.png"
  install -Dm644 "$_work/root/usr/share/icons/hicolor/256x256@2/apps/read-aware-desktop.png" \
    "$pkgdir/usr/share/icons/hicolor/256x256@2/apps/read-aware-desktop.png"

  install -Dm644 "$_work/root/usr/lib/ReadAware/gstreamer-1.0/libgsttauriasset.so" \
    "$pkgdir/usr/lib/ReadAware/gstreamer-1.0/libgsttauriasset.so"
}
