# Maintainer: Othavio Quiliao <othavi0 at users dot noreply dot github dot com>
pkgname=bloody-zap
pkgver=0.1.0
pkgrel=1
_blood=0.0.30
pkgdesc='Unofficial desktop client for WhatsApp, written in Blood'
arch=('x86_64')
url='https://github.com/othavi0/bloody-zap'
license=('MIT' 'Apache-2.0' 'BSD-3-Clause' 'ISC' 'Unicode-3.0')
depends=('glibc' 'libgcc' 'glib2' 'freetype2' 'harfbuzz' 'fontconfig' 'wayland' 'libxkbcommon' 'libxcb' 'libpipewire'
         'vulkan-icd-loader' 'vulkan-driver' 'hicolor-icon-theme' 'noto-fonts-emoji'
         'qrencode' 'sqlcipher' 'libsecret' 'openssl' 'libusrsctp' 'libsodium' 'mpg123' 'tlottie' 'opus' 'libwebp' 'wgpu-native')
makedepends=('clang' 'lld' 'patchelf' 'openh264' 'libfdk-aac')
optdepends=('org.freedesktop.secrets: store the key that encrypts your chats'
            'openh264: play videos and make video calls'
            'libfdk-aac: sound in videos'
            'xdg-desktop-portal: attach files'
            'wl-clipboard: copy and paste images on Wayland'
            'libcanberra: notification sounds'
            'pipewire-audio: sound and echo cancellation'
            'enchant: spell checking')
options=('!debug')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz"
        "https://github.com/anomalyco/blood/releases/download/v$_blood/blood-$_blood-linux-x86_64.tar.gz")
sha256sums=('340423342955a7f7a6ce3315a76902c04d5a5f2a18fe09949a2669e35608b3c6'
            '634709a5df3dcea0b6922ad6d48c426cfe92987f1457c4a13e678ab4915cf1ab')

build() {
  cd "$pkgname-$pkgver/app"
  # Blood targets x86-64-v3 by default, and this package is for any x86_64 CPU.
  export BLOOD_CPU=generic XDG_CACHE_HOME="$srcdir/cache"
  "$(find "$srcdir" -maxdepth 2 -name blood -type f)" build bloody_zap.main --release -o "$srcdir/bloody-zap"
  patchelf --remove-rpath "$srcdir/bloody-zap"
}

package() {
  install -Dm755 -t "$pkgdir/usr/bin" bloody-zap
  cd "$pkgname-$pkgver"
  install -Dm644 -t "$pkgdir/usr/share/applications" app/assets/bloody-zap.desktop
  install -Dm644 app/assets/icon.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/bloody-zap.svg"
  install -Dm644 -t "$pkgdir/usr/share/licenses/$pkgname" LICENSE THIRD-PARTY-NOTICES.md
}
