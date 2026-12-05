# Maintainer: reiyua <rei@reiyua.lol>
#
# AUR package: builds from the source tarball attached to the GitHub release.
# To update for a new release: bump pkgver, run 'updpkgsums' (pacman-contrib),
# then 'makepkg --printsrcinfo > .SRCINFO' and push to the AUR.
pkgname=uwctl
pkgver=0.2.0
pkgrel=1
pkgdesc="Keyboard lighting, fan curves and power modes for Uniwill/Tongfang gaming laptops"
arch=('any')
url="https://github.com/reiyua/UWCTL"
license=('GPL-2.0-or-later')
depends=('python' 'python-gobject' 'gtk4' 'libadwaita' 'systemd')
makedepends=('make')
checkdepends=('python-pytest')
optdepends=('acpi_call: EC access with the stock linux kernel'
            'acpi_call-lts: EC access with linux-lts'
            'acpi_call-dkms: EC access with any other kernel (needs matching headers)')
install=uwctl.install
source=("https://github.com/reiyua/UWCTL/releases/download/v${pkgver}/uwctl-${pkgver}.tar.gz")
sha256sums=('051cb787f021255c27e1c5fa98a9841bfb3f4bb5d94a1de25add7ca48d777a40')

check() {
    cd "uwctl-${pkgver}"
    python -m pytest -q tests
}

package() {
    cd "uwctl-${pkgver}"
    make install DESTDIR="${pkgdir}" PREFIX=/usr
    python -m compileall -q -d /usr/lib/uwctl "${pkgdir}/usr/lib/uwctl"
}
