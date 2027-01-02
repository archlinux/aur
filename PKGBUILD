# Maintainer: MegalithOfficial

pkgname='lettuceai-cuda-bin'
pkgver='3.0.4'
pkgrel=1
pkgdesc='AI character chat and roleplay (NVIDIA CUDA, prebuilt binary)'
arch=('x86_64')
url='https://www.lettuceai.app'
license=('AGPL-3.0-only')
depends=('glibc>=2.39' 'gcc-libs' 'gtk3' 'webkit2gtk-4.1' 'libsoup3' 'gst-plugins-base' 'gst-plugins-good' 'dbus' 'alsa-lib' 'wayland' 'libx11' 'xdg-utils' 'nvidia-utils')
optdepends=('xdg-desktop-portal: file dialogs (requires a desktop portal backend)' 'gnome-keyring: system keyring for API keys' 'gst-libav: playback of AAC audio' )
provides=('lettuceai=3.0.4')
conflicts=('lettuceai' 'lettuceai-bin' 'lettuceai-vulkan-bin')
options=('!strip' '!debug')
source=('LettuceAI_3.0.4_linux-x64-cuda.deb::https://github.com/LettuceAI/app/releases/download/v3.0.4/LettuceAI_3.0.4_linux-x64-cuda.deb')
sha256sums=('9b2751ceff736b01ed55772ff1c596cb5c51546351a4fad4c67f478446435574')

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
