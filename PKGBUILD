# Maintainer: MegalithOfficial

pkgname='lettuceai-cuda-bin'
pkgver='3.0.2'
pkgrel=1
pkgdesc='AI character chat and roleplay (NVIDIA CUDA, prebuilt binary)'
arch=('x86_64')
url='https://www.lettuceai.app'
license=('AGPL-3.0-only')
depends=('glibc>=2.39' 'gcc-libs' 'gtk3' 'webkit2gtk-4.1' 'libsoup3' 'dbus' 'alsa-lib' 'wayland' 'libx11' 'xdg-utils' 'nvidia-utils')
optdepends=('xdg-desktop-portal: file dialogs (requires a desktop portal backend)' 'gnome-keyring: system keyring for API keys' )
provides=('lettuceai=3.0.2')
conflicts=('lettuceai' 'lettuceai-bin' 'lettuceai-vulkan-bin')
options=('!strip' '!debug')
source=('LettuceAI_3.0.2_linux-x64-cuda.tar.gz::https://github.com/LettuceAI/app/releases/download/v3.0.2/LettuceAI_3.0.2_linux-x64-cuda.tar.gz')
sha256sums=('6ccfb9f9fc8011c8c84a79e55040721e5f6a9173cc55cce2f5b0b8f388633505')

_appname='lettuceai'
_archive_dir='LettuceAI_3.0.2_linux-x64-cuda'

package() {
  install -dm755 "$pkgdir/opt/$_appname" "$pkgdir/usr/bin"
  cp -a --no-preserve=ownership "$srcdir/$_archive_dir/." "$pkgdir/opt/$_appname/"
  printf '#!/bin/sh\nexec /opt/%s/AppRun "$@"\n' "$_appname" > "$pkgdir/usr/bin/$_appname"
  chmod 755 "$pkgdir/usr/bin/$_appname"
  install -Dm644 "$srcdir/$_archive_dir/.DirIcon" "$pkgdir/usr/share/pixmaps/$_appname.png"
  install -Dm644 "$srcdir/$_archive_dir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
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
