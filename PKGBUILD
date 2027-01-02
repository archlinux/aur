# Maintainer: Othavio Quiliao <othavi0 at users dot noreply dot github dot com>
pkgname=bloody-zap-bin
pkgver=0.1.0
pkgrel=1
pkgdesc='Unofficial desktop client for WhatsApp, written in Blood (prebuilt)'
arch=('x86_64')
url='https://github.com/othavi0/bloody-zap'
license=('MIT' 'Apache-2.0' 'BSD-3-Clause' 'ISC' 'Unicode-3.0' 'LGPL-2.1-or-later')
depends=('glibc' 'libgcc' 'glib2' 'freetype2' 'harfbuzz' 'fontconfig' 'wayland' 'libxkbcommon' 'libxcb' 'libpipewire'
         'vulkan-icd-loader' 'vulkan-driver' 'hicolor-icon-theme' 'noto-fonts-emoji'
         'libstdc++')
optdepends=('org.freedesktop.secrets: store the key that encrypts your chats'
            'openh264: play videos and make video calls'
            'libfdk-aac: sound in videos'
            'xdg-desktop-portal: attach files'
            'wl-clipboard: copy and paste images on Wayland'
            'libcanberra: notification sounds'
            'pipewire-audio: sound and echo cancellation'
            'enchant: spell checking')
provides=('bloody-zap')
conflicts=('bloody-zap')
options=('!strip' '!debug')
source=("$pkgname-$pkgver.tar.zst::$url/releases/download/v$pkgver/bloody-zap-linux-x86_64.tar.zst")
sha256sums=('81ba02ecd8f2fec740decfdf623695a7d20d8ca395a6fd2b679ef1219e811f1a')

package() {
  cd bloody-zap-linux-x86_64
  install -Dm755 -t "$pkgdir/usr/lib/bloody-zap/bin" bin/bloody-zap
  install -Dm755 -t "$pkgdir/usr/lib/bloody-zap/lib" lib/*
  install -d "$pkgdir/usr/bin" "$pkgdir/usr/share/licenses"
  ln -s ../lib/bloody-zap/bin/bloody-zap "$pkgdir/usr/bin/bloody-zap"
  cp -r share/applications share/icons "$pkgdir/usr/share"
  cp -r share/doc/bloody-zap "$pkgdir/usr/share/licenses/$pkgname"
}
