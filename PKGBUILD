# Maintainer: sTiKyt <stikyt@proton.me>
# Based on waveforum-bundle aur package from Paul B Davis <paul@dangersalad.com>
# Based on tracktion-7 aur package from Felipe F. Tonello <eu@felipetonello.com>
# Based on tracktion-6 aur package from boltbuckle <amygdala@cheerful.com>

pkgname=tracktion-waveform
pkgver=14.1.24
pkgrel=1
pkgdesc="Audio and MIDI Workstation (DAW)"
arch=('x86_64')
url="https://www.tracktion.com/"
license=('LicenseRef-Tracktion-EULA')
depends=(
  'alsa-lib'
  'fontconfig'
  'freetype2'
  'gcc-libs'
  'glib2'
  'glibc'
  'gtk3'
  'libatomic'
  'libglvnd'
  'libsoup3'
  'libusb'
  'webkit2gtk-4.1'
)
makedepends=('patchelf')
optdepends=(
  'ffmpeg: Audio/video import/export support'
  'jack: Low-latency audio server'
  'ladspa-plugins: LADSPA audio plugins'
  'lame: MP3 export support'
  'vst-plugins: VST audio plugins'
  'vst3-plugins: VST3 audio plugins'
)
provides=('waveform' "tracktion-waveform=${pkgver}")
conflicts=(
  'waveform-bundle'
  'tracktion-waveform-beta'
)
options=('!strip' '!debug')

_pathver="${pkgver//./}"
source_x86_64=("${pkgname}-${pkgver}.deb::https://downloads.tracktion.com/w14/${_pathver}/waveform14_${pkgver}_amd64.deb")
sha256sums_x86_64=('bf140e492107a568a0f86dddb73ac510c9fa5d5edb4bb1f2426415683fe61af5')

prepare() {
  ar x "${pkgname}-${pkgver}.deb"
}

package() {
  tar -xf data.tar.gz -C "${pkgdir}"

  # Fix executable stack flag and strip build machine runner RUNPATHs
  patchelf --clear-execstack "${pkgdir}/usr/bin/Waveform14"
  patchelf --remove-rpath "${pkgdir}/usr/bin/Waveform14"

  # Set compliant directory permissions (deb defaults to 775)
  find "${pkgdir}" -type d -exec chmod 755 '{}' +

  # Install bundled EULA
  install -Dm644 "$srcdir/../LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"

  # Standardize doc dir
  if [ -d "$pkgdir/usr/share/doc/Waveform14" ]; then
    mv "$pkgdir/usr/share/doc/Waveform14" "$pkgdir/usr/share/doc/$pkgname"
  fi
}
