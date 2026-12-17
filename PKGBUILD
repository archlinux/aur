# Maintainer: Fabio 'Lolix' Loli <fabio.loli@disroot.org> -> https://github.com/FabioLolix
# Contributor: Mattia Borda <mattiagiovanni.borda@icloud.com>
# Contributor: Evan Bush (PencilShavings) <eb.pencilshavings@protonmail.com>

pkgname=quickemu-git
pkgver=4.9.10.r109.gc0d03f9
pkgrel=1
pkgdesc="Quickly create and run optimised Windows, macOS and Linux desktop virtual machines"
arch=(any)
url="https://github.com/quickemu-project/quickemu"
license=(MIT)
depends=(
    bash
    cdrtools # mkisofs
    coreutils
    curl
    edk2-ovmf
    gawk
    grep
    jq
    mesa-utils # glxinfo
    pciutils
    procps-ng
    python
    qemu-desktop
    sed
    socat
    spice-gtk # spicy
    swtpm
    unzip
    usbutils
    util-linux
    xdg-user-dirs
    xorg-xrandr # xrandr
    zsync
    )
makedepends=(git)
optdepends=('quickgui: graphical user interface')
provides=(quickemu)
conflicts=(quickemu)
source=("git+$url.git")
b2sums=('SKIP')

pkgver() {
  cd "quickemu"
  git describe --long --tags --abbrev=7 | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

package() {
  cd "quickemu"
  install -Dm644 LICENSE -t "${pkgdir}/usr/share/licenses/${pkgname}"

  install -Dm755 chunkcheck  -t "${pkgdir}/usr/bin"
  install -Dm755 quickemu    -t "${pkgdir}/usr/bin"
  install -Dm755 quickget    -t "${pkgdir}/usr/bin"
  install -Dm755 quickreport -t "${pkgdir}/usr/bin"

  cd docs
  install -Dm644 quickemu.1      -t ${pkgdir}/usr/share/man/man1
  install -Dm644 quickget.1      -t ${pkgdir}/usr/share/man/man1
  install -Dm644 quickemu_conf.5 -t ${pkgdir}/usr/share/man/man5
}
