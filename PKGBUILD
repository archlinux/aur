# Maintainer: reakjra <reakjra@proton.me>
pkgname=mitsuki-bin
_pkgname=mitsuki
pkgver=0.28.0
pkgrel=1
pkgdesc='Qt/QML based wine apps launcher for Linux'
arch=('x86_64')
url='https://github.com/mitsuki-launcher/mitsuki'
license=('GPL-3.0-or-later')
depends=('qt6-base>=6.12' 'qt6-base<6.13' 'qt6-declarative>=6.12' 'qt6-declarative<6.13' 'qt6-svg' 'qt6-wayland' 'qt6-imageformats' 'qt6-multimedia'
         'openssl' 'xz' 'systemd-libs' 'libgcc' 'libstdc++' 'glibc'
         'hicolor-icon-theme')
optdepends=('plasma-integration: KDE Plasma theme integration'
            'vulkan-icd-loader: GPU selection and dxvk/vkd3d layers')
provides=("$_pkgname=$pkgver")
conflicts=("$_pkgname" 'omikuji')
options=('!strip')
_tarball="mitsuki-${pkgver}-x86_64.tar.zst"
source=("${url}/releases/download/v${pkgver}/${_tarball}")
sha256sums=('be1a5610ab76732786624eeacb0e7aa8f91788b5a06f5b50596efeca96c2084c')

package() {
    cp -a "$srcdir/usr" "$pkgdir/"
}
