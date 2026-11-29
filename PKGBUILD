# Maintainer: sTiKyt <stikyt@proton.me>
# Contributor: Paul B Davis <paul@dangersalad.com>

_pkgname=Waveform14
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
optdepends=(
    'ffmpeg: Audio/video import/export support'
    'jack: Low-latency audio server'
    'ladspa-plugins: LADSPA audio plugins'
    'lame: MP3 export support'
    'vst-plugins: VST audio plugins'
    'vst3-plugins: VST3 plugins'
)
makedepends=('patchelf')
provides=('waveform' "tracktion-waveform=${pkgver}")
noextract=("tracktion-waveform-${pkgver}.deb")
options=('!strip' '!debug')

_pathver="${pkgver//./}"
source=(
    "tracktion-waveform-${pkgver}.deb::https://downloads.tracktion.com/w14/${_pathver}/waveform14_${pkgver}_amd64.deb"
    "LICENSE"
)
sha256sums=(
    'bf140e492107a568a0f86dddb73ac510c9fa5d5edb4bb1f2426415683fe61af5'
    '530936c2dac25a3d86c3c14ebe841ea4012cb5fc897fa8b54ce7f7ec9a61f4d9'
)

prepare() {
    ar x "${pkgname}-${pkgver}.deb"
}

package() {
    tar -xf data.tar.gz -C "$pkgdir"

    # Upstream binary carries an executable stack flag and a RUNPATH pointing at
    # the build machine. The deb ships 775 directories, so normalize them.
    patchelf --clear-execstack "$pkgdir/usr/bin/$_pkgname"
    patchelf --remove-rpath "$pkgdir/usr/bin/$_pkgname"
    find "$pkgdir" -type d -exec chmod 755 '{}' +

    # Upstream doc dir is named after the app, not the package
    if [ -d "$pkgdir/usr/share/doc/$_pkgname" ]; then
        mv "$pkgdir/usr/share/doc/$_pkgname" "$pkgdir/usr/share/doc/$pkgname"
    fi

    # License
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
