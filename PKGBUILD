# Symulator jazdy SKN SpaceCoffee. Gotowe pliki binarne, bez kompilacji.
pkgname=sc-sim-bin
_pkgname=sc-sim
pkgver=085
pkgrel=1
pkgdesc="Car driving simulator in the real world (SKN SpaceCoffee)"
arch=('x86_64')
url="https://twoja-strona-lub-github.pl" # <-- UZUPEŁNIJ!
license=('custom')
depends=('glibc' 'gcc-libs' 'curl' 'ca-certificates' 'fontconfig' 'libglvnd' 'vulkan-icd-loader'
         'libx11' 'libxcursor' 'libxext' 'libxi' 'libxinerama' 'libxrandr' 'libxrender' 'libxkbcommon')
optdepends=('vulkan-driver: graphics card driver'
            'alsa-lib: audio via ALSA'
            'libpulse: audio via PulseAudio or PipeWire'
            'wayland: native Wayland window without XWayland')
provides=("$_pkgname" 'darko-autko')
conflicts=("$_pkgname" 'darko-autko')
options=('!strip' '!debug')
source=(
  "${_pkgname}-${pkgver}-linux.tar.zst::https://drive.usercontent.google.com/download?id=1JbSodtvLFaQdaQn8hOg9haQYkPHF8kT4&export=download&confirm=t"
  'sc-sim.sh'
  'sc-sim.desktop'
  'sc-sim.png'
)
sha256sums=('f03e0097804f9dd131b3ee3aa044b722cf8dc23376def17491d3df95715f80c4'
            '2df3e6cc44662b7bcb8d5b703567508eca905e2a3bc4858a40e5e12c2f28ecc9'
            '17f7731ed2b6a0ca59b0e00d3441915e360012ff3b9acf926c7e784240c42279'
            '29dd9baab7433af39dd51570fe3629bc9700c37f60ee598f6d6f900716edc595')

package() {
  install -d "$pkgdir/opt"
  cp -r --no-preserve=ownership "$srcdir/$_pkgname-$pkgver" "$pkgdir/opt/$_pkgname"
  install -Dm755 sc-sim.sh "$pkgdir/usr/bin/sc-sim"
  install -Dm644 sc-sim.desktop "$pkgdir/usr/share/applications/sc-sim.desktop"
  install -Dm644 sc-sim.png "$pkgdir/usr/share/icons/hicolor/256x256/apps/sc-sim.png"
  install -Dm644 "$srcdir/$_pkgname-$pkgver/LICENSES.txt" "$pkgdir/usr/share/licenses/$pkgname/LICENSES.txt"
}
