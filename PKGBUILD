# Maintainer: Orang Studio <https://github.com/Orang-Studio>
pkgname=orangtask-bin
_pkgname=orangtask
pkgver=3.0.0
pkgrel=1
pkgdesc="Native desktop client for OrangTask (prebuilt binary)"
arch=('x86_64')
url="https://task.oranges.lt"
license=('GPL-3.0-only')
depends=('qt6-base' 'qt6-declarative' 'qt6-svg' 'qt6-websockets' 'qtkeychain-qt6'
         'layer-shell-qt' 'hicolor-icon-theme')
optdepends=('krunner: search tasks from KRunner'
            'kwallet: store sign-in tokens in KWallet')
provides=("$_pkgname")
conflicts=("$_pkgname" "$_pkgname-git")
source=("$_pkgname-v${pkgver}-linux-x86_64.tar.gz::https://github.com/Orang-Studio/OrangTask/releases/download/v${pkgver}/orangtask-v${pkgver}-linux-x86_64.tar.gz")
sha256sums=('26926291da24fce546fafe62f5c4ec627c29d866c0376770343543d880a091a6')

package() {
  cp -a "$srcdir/usr" "$pkgdir/"
}
