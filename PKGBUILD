# Maintainer: Pando85 <pando855@gmail.com>
# Written by scripts/aur-package.py in https://github.com/pando85/kubidm. Do not change it in the AUR.

pkgname=kubidm-unixd-clients
pkgver=1.13.0rc7
pkgrel=1
_version=1.13.0-rc.7
pkgdesc='Sign in to a host with Kubidm accounts: daemon, PAM and NSS modules'
arch=('x86_64' 'aarch64')
url='https://github.com/pando85/kubidm'
license=('MPL-2.0')
# tpm2-tss creates the group "tss", which kubidm-unixd.service names. Nothing links to it.
depends=('glibc' 'gcc-libs' 'pam' 'tpm2-tss')
makedepends=('cargo' 'clang' 'lld')
# It also has the files and names of upstream Kanidm.
provides=('kanidm-unixd-clients')
conflicts=('kanidm-unixd-clients')
install=kubidm-unixd.install
# The C flags of makepkg, above all its LTO, do not mix with the linker that the build uses.
options=('!buildflags' '!lto')
source=("kubidm-$pkgver.tar.gz::$url/archive/refs/tags/v$_version.tar.gz")
sha256sums=('5fdc964f9b101d7b07a6ba099844731dc4435fd0076575fd5d206a91f351e6f7')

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
    # The same features as our Debian packages: no TPM.
    cargo build --frozen --release -p kubidm_unix_int -p nss_kubidm -p pam_kubidm
}

_completion() {
    find target/release/build -type f -path "*/completions/$1" -print -quit
}

package() {
    cd "kubidm-$_version"
    local program
    for program in kubidm_unixd kubidm_unixd_tasks kubidm-unix kubidm_ssh_authorizedkeys; do
        # /usr/sbin is a link to this directory, so the paths of the units and of sshd work.
        install -Dm755 "target/release/$program" "$pkgdir/usr/bin/$program"
        # The name of upstream Kanidm, which existing sshd_config files, scripts and units use.
        ln -s "$program" "$pkgdir/usr/bin/${program/kubidm/kanidm}"
    done

    # Existing files in /etc/pam.d and /etc/nsswitch.conf name the modules of upstream Kanidm.
    install -Dm755 target/release/libpam_kubidm.so "$pkgdir/usr/lib/security/pam_kubidm.so"
    ln -s pam_kubidm.so "$pkgdir/usr/lib/security/pam_kanidm.so"
    install -Dm755 target/release/libnss_kubidm.so "$pkgdir/usr/lib/libnss_kubidm.so.2"
    ln -s libnss_kubidm.so.2 "$pkgdir/usr/lib/libnss_kanidm.so.2"

    local debian=unix_integration/resolver_kanidm/debian
    install -Dm644 "$debian/kubidm-unixd.service" "$pkgdir/usr/lib/systemd/system/kubidm-unixd.service"
    install -Dm644 "$debian/kubidm-unixd-tasks.service" "$pkgdir/usr/lib/systemd/system/kubidm-unixd-tasks.service"
    install -Dm644 "$debian/kubidm-unixd.tmpfile" "$pkgdir/usr/lib/tmpfiles.d/kubidm-unixd.conf"

    # Samples only: no file of /etc, which belongs to the administrator.
    local samples="$pkgdir/usr/share/kubidm-unixd"
    install -Dm644 examples/unixd "$samples/unixd"
    install -Dm644 examples/unixd-safe-default "$samples/unixd-safe-default"
    install -Dm644 examples/kanidm "$samples/config"
    install -Dm644 examples/kanidm-safe-default "$samples/config-safe-default"
    install -Dm644 examples/sshd-config.conf "$samples/sshd-config.conf"

    for program in kubidm-unix kubidm_ssh_authorizedkeys; do
        install -Dm644 "$(_completion "$program.bash")" "$pkgdir/usr/share/bash-completion/completions/$program"
        install -Dm644 "$(_completion "_$program")" "$pkgdir/usr/share/zsh/site-functions/_$program"
        install -Dm644 "$(_completion "$program.fish")" \
            "$pkgdir/usr/share/fish/vendor_completions.d/$program.fish"
    done
    install -Dm644 LICENSE.md "$pkgdir/usr/share/licenses/$pkgname/LICENSE.md"
}
