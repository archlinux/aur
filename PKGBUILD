# Maintainer: Mostaqem <https://github.com/Mostaqem>
#
# Template: the "Publish to AUR" job in .github/workflows/deploy.yml fills
# pkgver from the release tag, resets pkgrel, fills the checksums
# (updpkgsums) and pushes this file with a fresh .SRCINFO to the AUR.
pkgname=mostaqem
pkgver=2.8.0
pkgrel=1
# The AUR once had pkgver=.2.7.0, which pacman ranks above 2.x.y.
# The epoch makes every new version an upgrade; it must never go down.
epoch=1
pkgdesc="Quran player for the desktop"
arch=('x86_64')
url="https://github.com/Mostaqem/mostaqem_desktop"
license=('LicenseRef-MCL')
depends=('gtk3' 'mpv' 'zenity')
options=('!strip' '!debug')
source=("$pkgname-$pkgver-x86_64.tar.gz::$url/releases/download/v$pkgver/mostaqem-linux-x86_64.tar.gz"
        "LICENSE-$pkgver::https://raw.githubusercontent.com/Mostaqem/mostaqem_desktop/v$pkgver/LICENSE")
sha256sums=('48e8bc79d911a0d7a2671ef202eae4aa4f80901ba2d7dee9f0ef6099c0a93080'
            'afec9a3e5b75116f4cbf80cacc57b33eed5ad8abf86d1284f101b614fac98856')

package() {
	cp -dr --no-preserve=ownership "$srcdir/usr" "$pkgdir/usr"
	install -Dm644 "$srcdir/LICENSE-$pkgver" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
