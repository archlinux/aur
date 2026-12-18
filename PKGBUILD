# Maintainer: Adrian Petrescu <adrian@apetre.sc>

pkgname=swhub-bin
pkgver=0.2.20
pkgrel=1
pkgdesc='Study, review, and play Go, with puzzles, KataGo analysis, and online play'
arch=('x86_64')
url='https://github.com/SoumyaK4/SWHub'
license=('LicenseRef-SWHub-Proprietary')
depends=('org.freedesktop.secrets' # won't get past its first screen without a keyring
         'alsa-lib' # dlopened for sound, so namcap can't see it
         'at-spi2-core' 'cairo' 'curl' 'fontconfig' 'freetype2' 'gdk-pixbuf2' 'glib2' 'glibc'
         'gtk3' 'harfbuzz' 'hicolor-icon-theme' 'libdrm' 'libepoxy' 'libgcc' 'libgomp' 'libsecret'
         'libsoup3' 'libstdc++' 'libx11' 'libxcomposite' 'libxdamage' 'libxext' 'libxfixes'
         'libxrandr' 'mesa' 'openssl-3' 'pango' 'sqlite' 'webkit2gtk-4.1' 'zlib')
optdepends=('ffmpeg: video to SGF'
            'yt-dlp: open web videos in video to SGF'
            'libpulse: voice chat'
            'pipewire-alsa: sound on PipeWire systems')
provides=('swhub')
conflicts=('swhub')
options=('!strip' '!debug')
# SWHub is closed source. This is upstream's own build for running against a distribution's
# libraries. Since 0.2.20 the AppImage uses the host's libstdc++, but it still carries Ubuntu
# 22.04's WebKitGTK, OpenSSL, GnuTLS, GStreamer and ICU, which Arch's updates never reach.
source=("$pkgname-$pkgver.tar.xz::$url/releases/download/SWHub-v$pkgver/SWHub-linux-x64-flatpak-payload-with-metadata.tar.xz"
        'swhub.thumbnailer')
sha256sums=('b75d6a637acd67cdf963bccee584bc01cfa98b9cbfa803f27b613b84d5ca1663'
            '66a6c2e7ba38ada542ffb9710dc4184346b66ef647c12ccb89b7f12ea128124f')

package() {
  local _id=io.github.soumyak4.SWHub

  install -d "$pkgdir"/usr
  cp -dr --no-preserve=ownership bin lib share "$pkgdir"/usr/

  # Outside Flatpak the window identifies itself as com.soumyak4.swhub
  sed -i 's/^StartupWMClass=.*/StartupWMClass=com.soumyak4.swhub/' \
    "$pkgdir"/usr/share/applications/$_id.desktop

  mv "$pkgdir"/usr/share/licenses/{$_id,$pkgname}
  install -Dm644 swhub.thumbnailer "$pkgdir"/usr/share/thumbnailers/$_id.thumbnailer
}
