# Maintainer: murkl <murkl@users.noreply.github.com>
# Stamped by aur/release.sh at a release, which fills the placeholders.

pkgname=arch-os-manager
pkgver=2.7.0
pkgrel=1
pkgdesc='Update, maintain and repair Arch Linux from one place'
arch=('x86_64')
url='https://github.com/murkl/arch-os-manager'
# The program, then Fira Code and the Nerd Fonts symbols it carries.
license=('GPL-3.0-or-later' 'OFL-1.1' 'MIT')
# checkupdates needs fakeroot, which pacman-contrib only suggests, config updates need
# diffutils, which base lacks, the AUR review reads packages with git, and a terminal
# finds the icons in ttf-nerd-fonts-symbols.
depends=('glibc' 'libgcc' 'dbus' 'sudo' 'pacman-contrib' 'fakeroot' 'diffutils' 'git' 'ttf-nerd-fonts-symbols')
makedepends=('cargo')
optdepends=(
    'paru: builds and updates packages from the AUR'
    'yay: builds and updates packages from the AUR'
    'flatpak: updates and cleans up Flatpak apps'
    'reflector: ranks the mirrors by speed'
    'fwupd: updates the firmware of the device'
    'libnotify: desktop notifications about new updates and questions'
    'meld: merges configuration updates side by side'
    'kdiff3: merges configuration updates side by side'
    'vim: merges configuration updates in the terminal'
)
# Cargo leaves out what a debug package would hold, and aur/release.sh takes one package.
options=('!debug')
provides=('system-manager')
conflicts=('system-manager')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/${pkgver}.tar.gz")
sha256sums=('978407821b98ea3d2449b03c06d539ac42bd62835b47c7c209b0029fc7cf1fe7')

prepare() {
    cd "${pkgname}-${pkgver}"
    export RUSTUP_TOOLCHAIN=stable
    cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

# Built as the release is, for its version.
build() {
    cd "${pkgname}-${pkgver}"
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    SM_VERSION="$pkgver" CARGO_NET_OFFLINE=true make build
}

# What ships answers with the version it was built for.
check() {
    cd "${pkgname}-${pkgver}"
    [ "$(target/release/system-manager --version)" = "system-manager ${pkgver}" ]
}

# The program switches the timer on for the user who runs it, at its first start or with
# `system-manager init`.
package() {
    cd "${pkgname}-${pkgver}"
    make DESTDIR="$pkgdir" PREFIX=/usr install
}
