# Maintainer: Luis Martinez <aur at lmartinez dot dev>
# Contributor: Alois~ <aloisianer@proton.me>

pkgname=twingate
pkgver=2026.351.7407
pkgrel=1
pkgdesc="Zero trust remote access client for resource and networks, based on twingate-bin"
arch=(x86_64 aarch64)
license=(LicenseRef-Proprietary)
url="https://twingate.com"
depends=(systemd cryptsetup dbus)
install=$pkgname.install
noextract=(twingate-${pkgver}-${CARCH}.tar.zst)
source_x86_64=(twingate-${pkgver}-x86_64.tar.zst::https://binaries.twingate.com/client/linux/ARCH/x86_64/stable/twingate-amd64.pkg.tar.zst)
source_aarch64=(twingate-${pkgver}-aarch64.tar.zst::https://binaries.twingate.com/client/linux/ARCH/aarch64/stable/twingate-arm64.pkg.tar.zst)
sha256sums_x86_64=('97a43e27c2cebbc652e20b0ea69dad193528b0a365307f7408fd51a4c955f380')
sha256sums_aarch64=('7e3e74a054faab898d46fed9032285926264fab91df49cec707f83b0331d5718')

package() {
    tar xf twingate-${pkgver}-${CARCH}.tar.zst \
        -C "$pkgdir" \
        --exclude ".MTREE" \
        --exclude ".INSTALL" \
        --exclude ".PKGINFO" \
        --exclude "var" \
        --exclude "run"
}
