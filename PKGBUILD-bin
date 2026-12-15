# Maintainer: ldgnu <ldgnu@users.noreply.github.com>
# Binary package (prebuilt) for minitone

pkgname=minitone-bin
pkgver=0.5.0
pkgrel=1
pkgdesc="TUI music player for YouTube, radio, Navidrome, local and Apple Music (prebuilt)"
arch=('x86_64' 'aarch64')
url="https://github.com/ldgnu/minitone"
license=('MIT')
depends=('mpv')
optdepends=(
  'yt-dlp: YouTube search and stream resolve'
  'ffmpeg: extra format support for mpv'
  'chromium: Apple Music playback (hidden Chromium driven over CDP)'
  'google-chrome: Apple Music playback, alternative to chromium'
)
provides=('minitone')
conflicts=('minitone')

# Map Arch arch → release asset arch name
_arch_map() {
  case "$CARCH" in
    x86_64)  echo amd64 ;;
    aarch64) echo arm64 ;;
    *)       echo "$CARCH" ;;
  esac
}
_goarch="$(_arch_map)"

source_x86_64=("${pkgname%-bin}-${pkgver}-linux-amd64.tar.gz::${url}/releases/download/v${pkgver}/minitone-${pkgver}-linux-amd64.tar.gz")
source_aarch64=("${pkgname%-bin}-${pkgver}-linux-arm64.tar.gz::${url}/releases/download/v${pkgver}/minitone-${pkgver}-linux-arm64.tar.gz")
# The release assets are uploaded after the tag is pushed. Until then keep SKIP
# and fill the sums in afterwards:
#   updpkgsums   # downloads the tarballs and rewrites both arrays
sha256sums_x86_64=('960a1146e9dddda244ba2d5e9359dd94bd3ba03bb0d92e2b34a1e5e7d0c30dc2')
sha256sums_aarch64=('ea310502120b0bb564ddb4504b8c85b65ccadf9f6dc4a44d5c7fc762a57e6301')

package() {
  install -Dm755 minitone "${pkgdir}/usr/bin/minitone"
  if [[ -f README.md ]]; then
    install -Dm644 README.md "${pkgdir}/usr/share/doc/minitone/README.md"
  fi
}
