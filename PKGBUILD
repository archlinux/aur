# Maintainer: MegalithOfficial

pkgname='lettuceai-bin'
pkgver='3.0.0'
pkgrel=1
pkgdesc='AI character chat and roleplay (CPU and Vulkan, prebuilt binary)'
arch=('x86_64')
url='https://www.lettuceai.app'
license=('AGPL-3.0-only')
depends=('glibc>=2.39' 'gcc-libs' 'gtk3' 'webkit2gtk-4.1' 'libsoup3' 'dbus' 'alsa-lib' 'wayland' 'libx11' 'xdg-utils' 'vulkan-icd-loader')
optdepends=('xdg-desktop-portal: file dialogs (requires a desktop portal backend)' 'gnome-keyring: system keyring for API keys' 'vulkan-driver: GPU acceleration for local models')
provides=('lettuceai=3.0.0')
conflicts=('lettuceai' 'lettuceai-cuda-bin' 'lettuceai-vulkan-bin')
options=('!strip' '!debug')
source=('LettuceAI_3.0.0_linux-x64.tar.gz::https://github.com/LettuceAI/app/releases/download/v3.0.0/LettuceAI_3.0.0_linux-x64.tar.gz')
sha256sums=('5b0684c7efa7ac623c7e6bc4b3aeb3d0aa7b3b5adfbf93c3a91c36037dd2ddc7')

_appname='lettuceai'
_archive_dir='LettuceAI_3.0.0_linux-x64'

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
