# Maintainer: MegalithOfficial

pkgname='lettuceai-bin'
pkgver='3.0.3'
pkgrel=1
pkgdesc='AI character chat and roleplay (CPU and Vulkan, prebuilt binary)'
arch=('x86_64')
url='https://www.lettuceai.app'
license=('AGPL-3.0-only')
depends=('glibc>=2.39' 'gcc-libs' 'gtk3' 'webkit2gtk-4.1' 'libsoup3' 'gst-plugins-base' 'gst-plugins-good' 'dbus' 'alsa-lib' 'wayland' 'libx11' 'xdg-utils' 'vulkan-icd-loader')
optdepends=('xdg-desktop-portal: file dialogs (requires a desktop portal backend)' 'gnome-keyring: system keyring for API keys' 'gst-libav: playback of AAC audio' 'vulkan-driver: GPU acceleration for local models')
provides=('lettuceai=3.0.3')
conflicts=('lettuceai' 'lettuceai-cuda-bin' 'lettuceai-vulkan-bin')
options=('!strip' '!debug')
source=('LettuceAI_3.0.3_linux-x64.deb::https://github.com/LettuceAI/app/releases/download/v3.0.3/LettuceAI_3.0.3_linux-x64.deb')
sha256sums=('5a8e96827c1ee9b7af636b18de3b5289a66c97eaab3d7b3b52d2ce8f46421163')

_appname='lettuceai'

package() {
  install -dm755 "$srcdir/deb" "$pkgdir/usr/bin" "$pkgdir/usr/lib/$_appname"
  bsdtar -xf "$srcdir"/data.tar.* -C "$srcdir/deb"
  install -Dm755 "$srcdir/deb/usr/bin/lettuceai" "$pkgdir/usr/lib/$_appname/bin/lettuceai"
  if [[ -d "$srcdir/deb/usr/lib/lettuceai-cuda" ]]; then
    install -Dm644 -t "$pkgdir/usr/lib/$_appname/lib/lettuceai-cuda" "$srcdir"/deb/usr/lib/lettuceai-cuda/*
  fi
  ln -s "/usr/lib/$_appname/bin/lettuceai" "$pkgdir/usr/bin/$_appname"
  install -Dm644 "$srcdir/deb/usr/share/icons/hicolor/256x256@2/apps/lettuceai.png" "$pkgdir/usr/share/pixmaps/$_appname.png"
  install -dm755 "$pkgdir/usr/share/applications"
  printf '%s\n' \
    '[Desktop Entry]' \
    'Type=Application' \
    'Name=LettuceAI' \
    'Comment=AI character chat and roleplay' \
    "Exec=$_appname %F" \
    "Icon=$_appname" \
    'Terminal=false' \
    'Categories=Utility;' \
    'MimeType=application/vnd.lettuceai.backup;application/vnd.lettuceai.uec+json;' \
    > "$pkgdir/usr/share/applications/com.lettuceai.app.desktop"
}
