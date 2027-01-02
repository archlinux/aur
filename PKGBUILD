# Maintainer: shrippen <mail+r079aujl at arianw dot de>
#
# The package of klang's GitHub release, repacked under its own name: nothing is built. Its
# files are those of `klang`, only the licences move to this name's folder.
pkgname=klang-bin
pkgver=0.2.0
pkgrel=1
pkgdesc="Music player for Navidrome with many ways of listening (from the release)"
arch=(x86_64)
url="https://github.com/shrippen/klang"
license=(EUPL-1.2)
depends=(alsa-lib breeze-icons dbus gcc-libs glibc hicolor-icon-theme kirigami qt6-base
         qt6-declarative qt6-svg vulkan-icd-loader)
optdepends=('kwallet: keeps the password (or another Secret Service)'
            'layer-shell-qt: the miniplayer beside the panel on Wayland'
            'libfdk-aac: HE-AAC and AAC with more than two channels'
            'pipewire-alsa: sound beside other programs'
            'libpulse: an equalizer for each output behind the default device')
provides=("klang=$pkgver")
conflicts=(klang)
# The release's files as they are.
options=(!strip !debug)
source=("$url/releases/download/v$pkgver/klang-$pkgver-1-x86_64.pkg.tar.zst")
sha256sums=('4fdbbf78fd7a456ca90bb98e0fbfce621ec055fc0c957cc2802b245bffb40dac')

package() {
  # Only usr: .PKGINFO and its like describe the release's package, not this one.
  cp -a --no-preserve=ownership usr "$pkgdir/"
  mv "$pkgdir/usr/share/licenses/klang" "$pkgdir/usr/share/licenses/$pkgname"
}
