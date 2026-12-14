# Maintainer: birdayz <https://github.com/birdayz>
# AUR package kaf-desktop-bin: the kaf desktop app, from the release AppImage.
# Rendered by `cargo run -p xtask -- render`. The AppImage is unpacked at build
# time (no FUSE needed at run time) into /usr/lib/kaf-desktop. Its bundled libraries are
# dropped: this package depends on the system ones instead (libxkbcommon, wayland, xcb).
pkgname=kaf-desktop-bin
pkgver=1.0.0
pkgrel=1
pkgdesc='Kaf desktop app: explore Kafka topics, consumer groups and schemas'
arch=('x86_64')
url='https://github.com/birdayz/kaf'
license=('Apache-2.0')
depends=('glibc' 'gcc-libs' 'fontconfig' 'vulkan-icd-loader' 'libxkbcommon' 'libxkbcommon-x11' 'wayland' 'libxcb' 'hicolor-icon-theme')
optdepends=('vulkan-radeon: Vulkan driver for AMD GPUs'
            'vulkan-intel: Vulkan driver for Intel GPUs'
            'nvidia-utils: Vulkan driver for NVIDIA GPUs'
            'kaf-bin: the kaf command line tool')
provides=('kaf-desktop')
options=('!strip' '!debug')
_tag='v1.0.0'
_rel="$url/releases/download/$_tag"
source_x86_64=("kaf-desktop-$pkgver.AppImage::$_rel/kaf-desktop_${_tag}_linux_amd64.AppImage"
               "kaf-desktop-$pkgver.desktop::$_rel/kaf-desktop_${_tag}.desktop"
               "kaf-desktop-$pkgver.png::$_rel/kaf-desktop_${_tag}.png")
noextract=("kaf-desktop-$pkgver.AppImage")
sha256sums_x86_64=('a8792a32684ca6ee9288d18deca34498227df9c52110f749f89a1008719a4737'
                   '6a703534e5d8942ebac7c6852bf851d499a3cbdcd731f122192831d84d211d82'
                   '59ec076884c18bfbf7aae7de9c0cb724ee530c38c22e466aca3c221da443807b')

build() {
  chmod +x "kaf-desktop-$pkgver.AppImage"
  "./kaf-desktop-$pkgver.AppImage" --appimage-extract > /dev/null
}

package() {
  install -d "$pkgdir/usr/lib/kaf-desktop" "$pkgdir/usr/bin"
  # The system libraries (see depends) replace the bundled ones.
  rm -rf squashfs-root/usr/lib
  cp -a squashfs-root/. "$pkgdir/usr/lib/kaf-desktop/"
  chmod -R u+rwX,go+rX,go-w "$pkgdir/usr/lib/kaf-desktop"
  ln -s /usr/lib/kaf-desktop/AppRun "$pkgdir/usr/bin/kaf-desktop"
  install -Dm644 "kaf-desktop-$pkgver.desktop" "$pkgdir/usr/share/applications/kaf-desktop.desktop"
  install -Dm644 "kaf-desktop-$pkgver.png" "$pkgdir/usr/share/icons/hicolor/256x256/apps/kaf-desktop.png"
  install -Dm644 squashfs-root/usr/share/doc/kaf-desktop/LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
