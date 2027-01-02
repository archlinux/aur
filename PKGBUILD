# Maintainer: le0nxx <le0nxx@users.noreply.github.com>
pkgname=vodka-continued-bin
_pkgbase=vodka-continued
pkgver=1.1.5
pkgrel=1
pkgdesc='Continuation of the VODKA Xbox Series compatibility layer and launcher (Linux build)'
arch=('x86_64')
url='https://git.gtahub.st/ClemEsBot1/vodka-continued'
license=('GPL-3.0-or-later')
depends=('bash' 'coreutils' 'curl' 'cabextract' 'umu-launcher' 'gtk3' 'webkit2gtk-4.1' 'hicolor-icon-theme')
optdepends=(
  'proton-ge-custom-bin: GE-Proton runtime (or Proton Experimental via Steam)'
  'nvidia-utils: Vulkan and ray tracing on NVIDIA GPUs'
  'vulkan-radeon: Vulkan on AMD GPUs'
)
provides=("$_pkgbase")
conflicts=("$_pkgbase")
options=(!strip !debug)

install='vodka-continued-bin.install'
source=(
  "vodka-continued-linux-${pkgver}.tar.gz::https://git.gtahub.st/ClemEsBot1/vodka-continued/releases/download/vodka-continued-${pkgver}/vodka-continued-linux-x86_64.tar.gz"
  'vodka-continued-launcher.sh'
  'vodka-continued.sh'
  'vodka-continued.desktop'
  'vodka-continued.png'
)
sha256sums=(
  'aa73a8b7d8bb3d48e72a4d230d55bfefe2d9f5d36286a1f78f46434f8720f44d'
  'SKIP'
  'SKIP'
  'SKIP'
  'SKIP'
)

package() {
  install -dm755 "$pkgdir/opt/$_pkgbase"
  bsdtar -xf "$srcdir/vodka-continued-linux-${pkgver}.tar.gz" -C "$pkgdir/opt/$_pkgbase" --strip-components=1

  chmod 755 "$pkgdir/opt/$_pkgbase/linux/"*.sh
  chmod -R a+rwX "$pkgdir/opt/$_pkgbase"

  install -Dm755 "$srcdir/vodka-continued-launcher.sh" "$pkgdir/usr/bin/vodka-continued-launcher"
  install -Dm755 "$srcdir/vodka-continued.sh" "$pkgdir/usr/bin/vodka-continued"
  install -Dm644 "$srcdir/vodka-continued.desktop" "$pkgdir/usr/share/applications/vodka-continued.desktop"
  install -Dm644 "$srcdir/vodka-continued.png" "$pkgdir/usr/share/icons/hicolor/128x128/apps/vodka-continued.png"
  install -Dm644 "$pkgdir/opt/$_pkgbase/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
