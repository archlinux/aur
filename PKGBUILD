# Maintainer: Zachary Fogg <me@zfo.gg>
pkgname=libasciichat
pkgver=0.16.114
pkgrel=1
pkgdesc="Development libraries and documentation for ascii-chat"
arch=('x86_64' 'aarch64')
url="https://ascii-chat.com"
license=('MIT')
depends=('ffmpeg' 'fontconfig' 'freetype2' 'fftw' 'icu' 'libsodium'
         'libnghttp2' 'libnghttp3' 'libngtcp2' 'libuv' 'libutf8proc'
         'libwebsockets' 'mimalloc' 'openssl' 'opus' 'pcre2' 'portaudio'
         'sqlite3' 'zstd')
makedepends=('tar')
optdepends=(
  'ascii-chat: ascii-chat runtime'
  'gnupg: GPG key support for authentication'
  'openssh: SSH key agent support for authentication'
  'yt-dlp: YouTube video source support'
)
provides=('libasciichat')
conflicts=('libasciichat')
options=('staticlibs' 'docs')

validpgpkeys=('F315D1B948F33B2102FBD7B6B95124621822044A')  # Zachary Fogg <me@zfo.gg>
source_x86_64=("$pkgname-$pkgver-Linux-amd64.tar.gz::https://github.com/zfogg/ascii-chat/releases/download/v$pkgver/$pkgname-$pkgver-Linux-amd64.tar.gz"
               "$pkgname-$pkgver-Linux-amd64.tar.gz.asc::https://github.com/zfogg/ascii-chat/releases/download/v$pkgver/$pkgname-$pkgver-Linux-amd64.tar.gz.asc")
source_aarch64=("$pkgname-$pkgver-Linux-arm64.tar.gz::https://github.com/zfogg/ascii-chat/releases/download/v$pkgver/$pkgname-$pkgver-Linux-arm64.tar.gz"
                "$pkgname-$pkgver-Linux-arm64.tar.gz.asc::https://github.com/zfogg/ascii-chat/releases/download/v$pkgver/$pkgname-$pkgver-Linux-arm64.tar.gz.asc")
sha256sums_x86_64=('141b9039c11e31f4731361f2aa04ac9e5a793f4ce5fa5c066aee11b89ad5bcfc'
                   'SKIP')
sha256sums_aarch64=('a956aa38fbe3c4d20d516417e216b66b1714cb83d5eadf7c906edc831702d8b4'
                    'SKIP')

package() {
  # Create directory structure
  mkdir -p "$pkgdir/usr"

  # Copy the prebuilt directory structure to /usr
  if [ -d "$srcdir/include" ]; then
    cp -r "$srcdir/include" "$pkgdir/usr/"
  fi
  if [ -d "$srcdir/lib" ]; then
    cp -r "$srcdir/lib" "$pkgdir/usr/"
  fi
  if [ -d "$srcdir/share" ]; then
    cp -r "$srcdir/share" "$pkgdir/usr/"
  fi

  # Copy etc if it exists
  if [ -d "$srcdir/etc" ]; then
    cp -r "$srcdir/etc" "$pkgdir/"
  fi

  # Install license if available
  if [ -f "$srcdir/LICENSE.txt" ]; then
    install -Dm644 "$srcdir/LICENSE.txt" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  elif [ -f "$srcdir/LICENSE" ]; then
    install -Dm644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  fi
}
