# Maintainer: le0nxx <le0nxx@users.noreply.github.com>
# Maintainer: AlphaJack <alphajack at tuta dot io>

pkgname=vodka-bin
_pkgbase=vodka
pkgver=0.9.2
pkgrel=2
pkgdesc='High-performance Xbox Series compatibility layer and desktop launcher (Linux build)'
arch=('x86_64')
url='https://vodka.build'
license=('GPL-3.0-or-later')
depends=('bash' 'umu-launcher' 'vulkan-driver' 'gtk3' 'webkit2gtk-4.1' 'hicolor-icon-theme' 'xdg-utils')
optdepends=('proton-ge-custom-bin>=1:GE_Proton11_16: Proton runtime (alternatively Proton Experimental from Steam)')
makedepends=('cabextract')
provides=("$_pkgbase")
conflicts=("$_pkgbase")
options=(!strip !debug)

install='vodka-bin.install'
# Microsoft's D3DCompiler_47 from the Windows SDK, as linux/setup.sh --install-compiler fetches it,
# installed beside vodka.exe since /opt is not writable at runtime
_cab='61d57a7a82309cd161a854a6f4619e52.cab'
_member='fil3585cb2ea5db13cc0838f8d06b5c9679'
source=(
  "vodka-linux-${pkgver}.tar.gz::https://git.gtahub.st/AlphaJack/vodka_backup/releases/download/v${pkgver}/vodka-linux-x86_64.tar.gz"
  "https://download.microsoft.com/download/38ab8f6d-3676-4860-ae84-3361308b9d7f/KIT_BUNDLE_WINDOWSSDK_MEDIACREATION/Installers/${_cab}"
  'vodka-launcher.sh'
  'vodka.sh'
  'vodka.desktop'
  'vodka.png'
)
sha256sums=(
  '5b596f2f89f71d0484621c9241eb1c0679089f4ed9fe825c3e7cc9c7d041fe1f'
  'd951f1eefc051643ed28a0ba8bee804097bb9d6e7ee309d5c1be04f8272c0486'
  'SKIP'
  'SKIP'
  'SKIP'
  'SKIP'
)
noextract=("$_cab")

prepare() {
  cabextract -q -L -F "$_member" -d "$srcdir" "$_cab"
  # same check as linux/setup.sh
  echo "3e56c1a0867aa04cbca948b3664fcac5d51275865cd044a45a3fd6ce636ee914  $_member" | sha256sum -c --quiet
}

package() {
  install -dm755 "$pkgdir/opt/$_pkgbase"
  bsdtar -xf "$srcdir/vodka-linux-${pkgver}.tar.gz" -C "$pkgdir/opt/$_pkgbase" --strip-components=1

  chmod 755 "$pkgdir/opt/$_pkgbase/linux/"*.sh
  install -Dm644 "$srcdir/$_member" "$pkgdir/opt/$_pkgbase/d3dcompiler_47.dll"

  install -Dm755 "$srcdir/vodka-launcher.sh" "$pkgdir/usr/bin/vodka-launcher"
  install -Dm755 "$srcdir/vodka.sh" "$pkgdir/usr/bin/vodka"
  install -Dm644 "$srcdir/vodka.desktop" "$pkgdir/usr/share/applications/vodka.desktop"
  install -Dm644 "$srcdir/vodka.png" "$pkgdir/usr/share/icons/hicolor/128x128/apps/vodka.png"
  install -Dm644 "$pkgdir/opt/$_pkgbase/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 -t "$pkgdir/usr/share/licenses/$pkgname/licenses" "$pkgdir/opt/$_pkgbase/licenses/"*
}
