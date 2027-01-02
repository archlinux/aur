# Maintainer: Pando85 <pando855@gmail.com>
# Written by scripts/aur-package.py in https://github.com/pando85/kubidm. Do not change it in the AUR.

pkgname=kubidm-clients
pkgver=1.13.0rc8
pkgrel=1
_version=1.13.0-rc.8
pkgdesc='Command line client of the Kubidm identity management server'
arch=('x86_64' 'aarch64')
url='https://github.com/pando85/kubidm'
license=('MPL-2.0')
depends=('glibc' 'gcc-libs' 'systemd-libs')
makedepends=('cargo' 'clang' 'lld')
# It also installs the command "kanidm".
provides=('kanidm-clients')
conflicts=('kanidm-clients')
# The C flags of makepkg, above all its LTO, do not mix with the linker that the build uses.
options=('!buildflags' '!lto')
source=("kubidm-$pkgver.tar.gz::$url/archive/refs/tags/v$_version.tar.gz")
sha256sums=('de993a1fc85bf778794f553090257342868069d5030202982875632f19ed1699')

prepare() {
    cd "kubidm-$_version"
    export RUSTUP_TOOLCHAIN=stable
    cargo fetch --locked --target "$CARCH-unknown-linux-gnu"
}

build() {
    cd "kubidm-$_version"
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    export KUBIDM_BUILD_PROFILE=release_linux
    cargo build --frozen --release -p kubidm_tools --bin kubidm
}

_completion() {
    find target/release/build -type f -path "*/completions/$1" -print -quit
}

package() {
    cd "kubidm-$_version"
    install -Dm755 target/release/kubidm "$pkgdir/usr/bin/kubidm"
    ln -s kubidm "$pkgdir/usr/bin/kanidm"

    install -Dm644 "$(_completion kubidm.bash)" "$pkgdir/usr/share/bash-completion/completions/kubidm"
    install -Dm644 "$(_completion _kubidm)" "$pkgdir/usr/share/zsh/site-functions/_kubidm"
    install -Dm644 "$(_completion kubidm.fish)" "$pkgdir/usr/share/fish/vendor_completions.d/kubidm.fish"

    # A sample only. A file in /etc/kubidm would hide the /etc/kanidm/config of a host that moves over.
    install -Dm644 examples/config "$pkgdir/usr/share/kubidm/config"
    install -Dm644 LICENSE.md "$pkgdir/usr/share/licenses/$pkgname/LICENSE.md"
}
