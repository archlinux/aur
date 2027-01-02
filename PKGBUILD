# Original Author: Firegem <mrfiregem [at] protonmail [dot] ch>
# Maintainer: Rolv Apneseth <rolv.apneseth [at] gmail [dot] com>

pkgname=wpaperd-git
pkgver=r474.483225a
pkgrel=1
pkgdesc='Modern wallpaper daemon for Wayland'
arch=('x86_64')
url='https://github.com/danyspin97/wpaperd'
license=('GPL-3.0-or-later')
depends=('jemalloc' 'libxkbcommon' 'mesa' 'wayland')
makedepends=('dav1d' 'cargo' 'scdoc' 'git')
optdepends=('dav1d: for loading avif images')
provides=("${pkgname%-git}")
conflicts=("${pkgname%-git}")
source=("${pkgname}::git+${url}.git")
md5sums=('SKIP')
options=(!debug !lto)

pkgver() {
    cd "${srcdir}/${pkgname}"
    printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

prepare() {
    cd "${srcdir}/${pkgname}"
    export RUSTUP_TOOLCHAIN=stable
    cargo fetch --locked --target "$(rustc --print host-tuple)"
}

build() {
    cd "${srcdir}/${pkgname}"
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    export JEMALLOC_OVERRIDE=/usr/lib/libjemalloc.so
    export CARGO_FEATURE_UNPREFIXED_MALLOC_ON_SUPPORTED_PLATFORMS=1
    cargo build --frozen --release --all-features
    scdoc < man/wpaperd-output.5.scd > man/wpaperd-output.5
}

package() {
    cd "${srcdir}/${pkgname}"
    target_dir="target/release"
    daemon="${pkgname%-git}"
    cli="wpaperctl"

    # Binaries
    install -Dm0755 -t "${pkgdir}/usr/bin" "${target_dir}/${daemon}"
    install -Dm0755 -t "${pkgdir}/usr/bin" "${target_dir}/${cli}"

    # README
    install -Dm 644 README.md "${pkgdir}/usr/share/doc/${daemon}/README.md"

    # Man
    man_target_dir="${target_dir}/build/man"
    install -Dm 644 -t "${pkgdir}/usr/share/man/man5" "man/${daemon}-output.5"
    install -Dm 644 -t "${pkgdir}/usr/share/man/man1" "${man_target_dir}/${daemon}.1"
    install -Dm 644 -t "${pkgdir}/usr/share/man/man1" ${man_target_dir}/wpaperctl.1

    # Completions
    comp_target_dir="${target_dir}/build/completions"
    install -Dm 644 -t "${pkgdir}/usr/share/bash-completion/completions" "${comp_target_dir}/${daemon}.bash"
    install -Dm 644 -t "${pkgdir}/usr/share/bash-completion/completions" "${comp_target_dir}/${cli}.bash"
    install -Dm 644 -t "${pkgdir}/usr/share/fish/vendor_completions.d" "${comp_target_dir}/${daemon}.fish"
    install -Dm 644 -t "${pkgdir}/usr/share/fish/vendor_completions.d" "${comp_target_dir}/${cli}.fish"
    install -Dm 644 -t "${pkgdir}/usr/share/zsh/site-functions" "${comp_target_dir}/_${daemon}"
    install -Dm 644 -t "${pkgdir}/usr/share/zsh/site-functions" "${comp_target_dir}/_${cli}"
}
