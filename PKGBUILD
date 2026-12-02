# Maintainer: Darvin Delgado <dnmodder at gmail dot com>

_pkgname=MangoHud
pkgname=mangohud-git
pkgver=0.8.5.r21.g7eba69b
pkgrel=1
pkgdesc="A Vulkan overlay layer for monitoring FPS, temperatures, CPU/GPU load and more"
url='https://github.com/flightlessmango/MangoHud'
license=('MIT')
arch=('x86_64')
makedepends=(
    'appstream'
    'cmocka'
    'dbus'
    'git'
    'gperf'
    'glslang'
    'libxnvctrl'
    'libxrandr'
    'meson'
    'python-mako'
    'vulkan-headers'
    'wayland-protocols'
)
depends=(
    'glfw'
    'glibc'
    'hicolor-icon-theme'
    'libdrm'
    'libgcc'
    'libglvnd'
    'libstdc++'
    'libx11'
    'libxcb'
    'libxi'
    'libxkbcommon'
    'mesa'
    'python'
    'python-matplotlib'
    'python-numpy'
    'sh'
    'vulkan-icd-loader'
    'wayland'
    'yaml-cpp'
)
optdepends=(
    'dbus: media player info (MPRIS)'
    'libxnvctrl: NVIDIA GPU metrics on older GPUs'
)
provides=('mangohud' 'mangoapp')
replaces=('mangoapp')
conflicts=('mangohud' 'mangohud-common-git' 'mangoapp')
source=("$_pkgname::git+$url")
sha512sums=('SKIP')

pkgver() {
    cd $_pkgname
    git describe --tags --long --abbrev=7 | sed 's/^v//;s/-rc[0-9]\+-/-/;s/\([^-]*-g\)/r\1/;s/-/./g'
}

build() {
    arch-meson "$_pkgname" build \
        -Dmangoapp=true \
        -Dmangohudctl=true \
        -Dbasu:libcap=disabled \
        -Dbasu:audit=disabled \
        --wrap-mode=default

    meson compile -C build
}

package() {
    # basu would install a busctl helper and dev files that are not part of MangoHud
    meson install -C build --skip-subprojects basu --destdir "$pkgdir"

    install -Dm 0644 "$_pkgname/LICENSE" -t "$pkgdir/usr/share/licenses/$pkgname/"
}
