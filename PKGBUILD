# Maintainer: John-Michael Mulesa <jmulesa at gmail dot com>
# Contributor: Alan Jenkins <alan.james.jenkins [at] gmail [dot] com>
# Contributor: NiteHogg <keith.b.elliott [at] gmail [dot] com>
# Contributor: Slash <demodevil5 [at] yahoo [dot] com>
# Contributor: Karsten Anderson <orbitcoder@gmail.com>

pkgname=ut2004-bin
pkgver=3374
_preview=rc3
_build=fc0484d6
pkgrel=10
pkgdesc="Unreal Tournament 2004 ECE native binaries (OldUnreal)"
arch=('x86_64' 'aarch64')
url="https://github.com/OldUnreal/UT2004Patches"
license=('LicenseRef-OldUnreal')
depends=('ut2004-data' 'sdl3' 'openal' 'libgcc' 'libstdc++' 'glibc' 'alsa-lib' 'libgl' 'hicolor-icon-theme')
optdepends=('pipewire-alsa: route ALSA audio through PipeWire (required for sound on default Arch installs)'
            'pulseaudio-alsa: route ALSA audio through PulseAudio (alternative to pipewire-alsa)')
provides=('ut2004')
conflicts=('ut2004-gog' 'ut2004-steam')
replaces=('ut2004-gog')
options=('!strip' '!debug')
source=("https://github.com/OldUnreal/UT2004Patches/releases/download/${pkgver}-${_preview}/OldUnreal-UT2004Patch${pkgver}-Linux-${_build}.tar.bz2"
        "LICENSE-${pkgver}-${_preview}.md::https://raw.githubusercontent.com/OldUnreal/UT2004Patches/${pkgver}-${_preview}/LICENSE.md"
        "install.sh"
        "ut2004.sh"
        "ut2004.desktop"
        "ut2004.png"
        "README.md")
sha256sums=('d79eb45fda3ace2b7a68e6a0b9730b7d6602004b111e0b16f3f7cc28f3111572'
            'e6dadad5fccc4a9f41886b5db2ca06b5a5fe019fdd06ac66d3ef5e5dcb6a4391'
            '5a63bdcbbbc2d0d3b75c341b0cbd08d3d341e740eb8e4709a94799d3a802e68f'
            '36a09c4632c041b4b49112b3b9e53b2a1d07f07d2cf96edf9692d4d14a3ac31e'
            '2bfd8b158dd8f7681d54adf10918d0e7a23e4e72df90716f56c8d21806604c3f'
            '1b39cc33426331b4bfa53012107ac14b7260bfa9b9e9cd7e23278b08338a3f41'
            '2d6e525ecece9a898c4684b4a956edb507baf3e119b4394306687c22cc6d336d')

package() {
    sh install.sh "${srcdir}" "${srcdir}" "${pkgdir}" "${CARCH}"
    install -Dm644 "LICENSE-${pkgver}-${_preview}.md" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE.md"
}
