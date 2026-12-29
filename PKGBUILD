pkgver=102
_gdrive_id="1JVV6vNa36Voy4vVId8E2VfhQm8ID-A7i"

pkgname=sc-sim-bin
_pkgname=sc-sim
pkgrel=1
pkgdesc="Car driving simulator in the real world (SKN SpaceCoffee)"
arch=('x86_64')
url="https://mlasak.pl"
license=('custom')
depends=('glibc' 'gcc-libs' 'curl' 'ca-certificates' 'fontconfig' 'libglvnd' 'vulkan-icd-loader'
         'libx11' 'libxcursor' 'libxext' 'libxi' 'libxinerama' 'libxrandr' 'libxrender' 'libxkbcommon')
optdepends=('vulkan-driver: graphics card driver'
            'alsa-lib: audio via ALSA'
            'libpulse: audio via PulseAudio or PipeWire'
            'wayland: native Wayland window without XWayland')
provides=("$_pkgname")
conflicts=("$_pkgname")
options=('!strip' '!debug')
source=(
  "${_pkgname}-${pkgver}-linux.tar.zst::https://drive.usercontent.google.com/download?id=${_gdrive_id}&export=download&confirm=t"
  'sc-sim.sh'
  'sc-sim.desktop'
  'sc-sim.png'
)
sha256sums=('054588d2fda335a34c60bc13062dd573df6377fa9761585b403218c8626b84c2'
            '00e8c04653972bec6c63d4c61ba3fd4606be705d280d56d951b0d49ddaea5191'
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
