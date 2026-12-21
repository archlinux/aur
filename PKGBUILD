# Maintainer: Orang Studio <https://github.com/Orang-Studio>
pkgname=orangtask-bin
_pkgname=orangtask
pkgver=2.1.5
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
sha256sums=('e80651b2f7b1c2a788e18688b893caee1a2595ef137bd5814e0ea13c87c6a553')

package() {
  cp -a "$srcdir/usr" "$pkgdir/"
}
