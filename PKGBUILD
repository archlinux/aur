pkgname=fenriz-maintenance-bin
pkgver=0.2.2
pkgrel=1
pkgdesc="System updates and maintenance for Arch Linux (Binary Release)"
arch=('x86_64')
url="https://github.com/zackb/fenriz"
license=('MIT')
depends=('gtk4' 'glib2' 'json-glib' 'libsoup3' 'pacman' 'flatpak' 'fwupd' 'polkit')
optdepends=('git: AUR updates'
            'base-devel: AUR updates'
            'pacman-contrib: merge config files'
            'sudo: merge config files'
            'fenriz-bar: indicator on the bar')
provides=('fenriz-maintenance')
conflicts=('fenriz-maintenance' 'fenriz-maintenance-git')
source=("${url}/releases/download/v${pkgver}/fenriz-maintenance-${pkgver}.tar.gz")
sha256sums=('e3d224d3957bf909b19d310497bb898572abb36db491b26261aa9efd0e3efacc')

package() {
    cd "fenriz-maintenance-${pkgver}"

    cp -dr --no-preserve=ownership usr "$pkgdir/"
}
