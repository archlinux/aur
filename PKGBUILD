# Maintainer: John Mylchreest <jmylchreest@gmail.com>
#
# VCS package: builds from the latest main. Useful for testing
# unreleased changes; tracks the current development tip.

pkgname=awob-git
pkgver=0.1.10
pkgrel=1
pkgdesc='Wayland overlay bar with a daemon and CLI'
arch=('x86_64' 'aarch64')
url="https://github.com/jmylchreest/awob"
license=('MIT')
depends=('pipewire' 'libudev.so' 'libxkbcommon' 'glibc' 'libgcc')
makedepends=('cargo' 'git' 'pkgconf' 'clang')
optdepends=(
    'pactl: volume / mute keybinds'
    'brightnessctl: brightness keybinds'
)
# awob-git is the "kitchen sink" source build — it installs the daemon,
# the CLI, every official listener, the systemd unit, and the stock
# themes. So it conflicts with every binary package that ships any of
# the same files.
provides=(
    'awob'
    'awob-daemon'
    'awob-listener-pipewire'
    'awob-listener-battery'
    'awob-listener-backlight'
    'awob-listener-keyboard-backlight'
    'awob-listener-wob'
    'awob-listener-power-profile'
)
conflicts=(
    'awob'
    'awob-bin'
    'awob-listener-pipewire-bin'
    'awob-listener-battery-bin'
    'awob-listener-backlight-bin'
    'awob-listener-keyboard-backlight-bin'
    'awob-listener-wob-bin'
    'awob-listener-power-profile-bin'
)
_helper=02e753e54d6c8b2fce4905083af46950d1a94aaf
source=(
    "git+${url}.git"
    "git-version-$_helper.sh::https://raw.githubusercontent.com/jmylchreest/gha/$_helper/git-version.sh"
)
sha256sums=(
    'SKIP'
    '9b23d77c6f20a07af22c419854b981388ade609d7da4ed496c264e61b2d272ab'
)

pkgver() {
    source "$srcdir/git-version-$_helper.sh" || return 1
    arch_pkgver "$srcdir/awob"
}

prepare() {
    cd "${srcdir}/${pkgname%-git}"
    # Fetch deps up front so the build step doesn't need network.
    cargo fetch --locked --target "$CARCH-unknown-linux-gnu"
}

build() {
    cd "${srcdir}/${pkgname%-git}"
    # `--locked` makes the build reproducible against Cargo.lock.
    # `--frozen` would be stricter but conflicts with cargo's
    # behaviour when the registry needs to be re-read.
    export RUSTFLAGS="${RUSTFLAGS:--C target-cpu=native}"
    cargo build --release --locked --workspace
}

package() {
    cd "${srcdir}/${pkgname%-git}"

    for bin in awob awob-daemon \
               awob-listener-pipewire \
               awob-listener-battery \
               awob-listener-backlight \
               awob-listener-keyboard-backlight \
               awob-listener-power-profile \
               awob-listener-wob; do
        install -Dm755 "target/release/${bin}" "${pkgdir}/usr/bin/${bin}"
    done

    install -dm755 "${pkgdir}/usr/share/awob"
    cp -r themes "${pkgdir}/usr/share/awob/"

    install -Dm644 contrib/systemd/awob.service \
        "${pkgdir}/usr/lib/systemd/user/awob.service"
    # The shipped unit defaults to %h/.cargo/bin/awob-daemon for users
    # who `cargo install`. The Arch package installs to /usr/bin, so
    # rewrite the path here.
    sed -i 's|^ExecStart=%h/.cargo/bin/awob-daemon$|ExecStart=/usr/bin/awob-daemon|' \
        "${pkgdir}/usr/lib/systemd/user/awob.service"

    install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
    install -Dm644 README.md "${pkgdir}/usr/share/doc/${pkgname}/README.md"
}
