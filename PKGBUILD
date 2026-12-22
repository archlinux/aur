# Maintainer: Davide Secco
# Contributor: Sergio Losito <shape93@gmail.com>
pkgname=psa-update-bin
pkgbase=psa-update-bin
pkgdesc='CLI alternative to PSA (Peugeot / Citroën / DS / Opel) infotainment system update (NAC / RCC firmware and navigation maps), hopefully more robust.'
pkgver=1.0.14
pkgrel=1
arch=('x86_64')
url='https://github.com/zeld/psa-update'
license=('UNLICENSE')
depends=('openssl')
source=("psa-update-${pkgver}-x86_64-unknown-linux-gnu.tar.gz"::"${url}/releases/download/${pkgver}/psa-update-${pkgver}-x86_64-unknown-linux-gnu.tar.gz")
noextract=("psa-update-${pkgver}-x86_64-unknown-linux-gnu.tar.gz"::"${url}/releases/download/${pkgver}/psa-update-${pkgver}-x86_64-unknown-linux-gnu.tar.gz")
sha256sums=('f87c45ff575f9869bafe9e5944095d8f45774e333078582e2445daf565c9076d')

package() {
     cd "psa-update-${pkgver}-x86_64-unknown-linux-gnu"
     install -Dm755 "psa-update" "$pkgdir/usr/bin/psa-update"
     install -Dm644 LICENCE.md "$pkgdir/usr/share/licenses/psa-update/LICENSE"
}

