# Maintainer: Sebastian Wiesner <sebastian@swsnr.de>

pkgname=turnon
pkgver=2026.12.13
pkgrel=1
pkgdesc='Turn on devices in your network'
url='https://codeberg.org/swsnr/turnon'
arch=(x86_64)
license=(EUPL-1.2)
depends=(glibc
         libstdc++
         kcoreaddons
         kdbusaddons
         kwindowsystem
         ki18n
         kirigami
         qqc2-desktop-style
         qt6-base
         qt6-scxml
         qt6-declarative)
makedepends=(git extra-cmake-modules)
source=("git+${url}#tag=v${pkgver}")
sha256sums=('f5df6727c39f8e86daaafb310df4899714fe87729a23611e9fcfd3b0df77c537')

verify() {
    cat > "${srcdir}/allowed-signers" <<EOF
sebastian@swsnr.de ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIBmga3fwFXxHTireSwL/YLdNpOuQcJXB8hW4FwOc6SCm
EOF
    git -C "${pkgname}" -c gpg.ssh.allowedSignersFile="${srcdir}/allowed-signers" \
        verify-tag "v${pkgver}"
}

build() {
  local cmake_options=(
    -B build
    -S "${pkgname}"
    -W no-author
    -D CMAKE_BUILD_TYPE=None
    -D CMAKE_INSTALL_PREFIX=/usr
    -D BUILD_TESTING=OFF
  )
  cmake "${cmake_options[@]}"
  cmake --build build
}

package() {
  DESTDIR="${pkgdir}" cmake --install build
}
