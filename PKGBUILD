# Maintainer: Pando85 <pando855@gmail.com>
# Written by scripts/aur-package.py in https://github.com/pando85/kubidm. Do not change it in the AUR.

pkgname=kubidm-unixd-clients-bin
pkgver=1.13.0rc7
pkgrel=1
_version=1.13.0-rc.7
pkgdesc='Sign in to a host with Kubidm accounts: daemon, PAM and NSS modules (release binaries)'
arch=('x86_64' 'aarch64')
url='https://github.com/pando85/kubidm'
license=('MPL-2.0')
# tpm2-tss creates the group "tss", which kubidm-unixd.service names. Nothing links to it.
depends=('glibc' 'gcc-libs' 'pam' 'tpm2-tss')
# It also has the files and names of upstream Kanidm.
provides=("kubidm-unixd-clients=$pkgver" 'kanidm-unixd-clients')
conflicts=('kubidm-unixd-clients' 'kanidm-unixd-clients')
install=kubidm-unixd.install
options=('!debug')
# The Debian packages of the release, which are built on Debian 12. Their programs and modules need
# only glibc, libgcc and libpam.
_release="$url/releases/download/v$_version"
source_x86_64=(
    "$_release/kubidm-unixd_$_version-1_amd64.deb"
    "$_release/libpam-kubidm_$_version-1_amd64.deb"
    "$_release/libnss-kubidm_$_version-1_amd64.deb"
)
source_aarch64=(
    "$_release/kubidm-unixd_$_version-1_arm64.deb"
    "$_release/libpam-kubidm_$_version-1_arm64.deb"
    "$_release/libnss-kubidm_$_version-1_arm64.deb"
)
# makepkg would unpack the three on top of each other.
noextract=("${source_x86_64[@]##*/}" "${source_aarch64[@]##*/}")
sha256sums_x86_64=('3317143399cdfeba8bfc83edd3a2c02121adae1ee88920dc4edbeccdeb765a24' '20f878a60a37217aa0e637aaf6bcb0ca43e55a8d69bd2b2af445fe2d127d22aa' '1b8addc23137c5fde747565f22085e8a981b19d4f1642c986203843f1fa65653')
sha256sums_aarch64=('95aadbc91485bc23632e772a822a1221df4f66ce75ffd3b008a54ab0bc93b9e3' 'e87967950ee6db9acab0d5c24788aa82a0ea4898dac488d4d307c482f7e275ec' 'a71c5ce92aa0aba9248e006a10919e8fa2c8fab1a291657eea415a156706e3b9')

package() {
    local debarch=amd64
    if [[ "$CARCH" == aarch64 ]]; then
        debarch=arm64
    fi
    local root="$srcdir/root" name
    rm -rf "$root"
    mkdir "$root"
    for name in kubidm-unixd libpam-kubidm libnss-kubidm; do
        bsdtar -xOf "$srcdir/${name}_$_version-1_$debarch.deb" 'data.tar.*' | bsdtar -xf - -C "$root"
    done

    local program
    for program in kubidm_unixd kubidm_unixd_tasks kubidm-unix kubidm_ssh_authorizedkeys; do
        # /usr/sbin is a link to this directory, so the paths of the units and of sshd work.
        install -Dm755 "$root/usr/sbin/$program" "$pkgdir/usr/bin/$program"
        # The name of upstream Kanidm, which existing sshd_config files, scripts and units use.
        ln -s "$program" "$pkgdir/usr/bin/${program/kubidm/kanidm}"
    done

    # Existing files in /etc/pam.d and /etc/nsswitch.conf name the modules of upstream Kanidm.
    install -Dm755 "$root"/usr/lib/*/security/pam_kubidm.so "$pkgdir/usr/lib/security/pam_kubidm.so"
    ln -s pam_kubidm.so "$pkgdir/usr/lib/security/pam_kanidm.so"
    install -Dm755 "$root"/usr/lib/*/libnss_kubidm.so.2 "$pkgdir/usr/lib/libnss_kubidm.so.2"
    ln -s libnss_kubidm.so.2 "$pkgdir/usr/lib/libnss_kanidm.so.2"

    local file
    for file in systemd/system/kubidm-unixd.service systemd/system/kubidm-unixd-tasks.service \
        tmpfiles.d/kubidm-unixd.conf; do
        install -Dm644 "$root/usr/lib/$file" "$pkgdir/usr/lib/$file"
    done

    # Samples only: no file of /etc, which belongs to the administrator.
    local samples="$pkgdir/usr/share/kubidm-unixd"
    for file in unixd unixd-safe-default config config-safe-default; do
        install -Dm644 "$root/usr/share/kubidm-unixd/$file" "$samples/$file"
    done
    install -Dm644 "$root/etc/ssh/sshd_config.d/10-kubidm.conf" "$samples/sshd-config.conf"

    # The packages of releases up to 1.13.0-rc.6 have no completions.
    for program in kubidm-unix kubidm_ssh_authorizedkeys; do
        if [[ -f "$root/usr/share/bash-completion/completions/$program" ]]; then
            install -Dm644 "$root/usr/share/bash-completion/completions/$program" \
                "$pkgdir/usr/share/bash-completion/completions/$program"
        fi
        if [[ -f "$root/usr/share/zsh/vendor-completions/_$program" ]]; then
            install -Dm644 "$root/usr/share/zsh/vendor-completions/_$program" \
                "$pkgdir/usr/share/zsh/site-functions/_$program"
        fi
        if [[ -f "$root/usr/share/fish/vendor_completions.d/$program.fish" ]]; then
            install -Dm644 "$root/usr/share/fish/vendor_completions.d/$program.fish" \
                "$pkgdir/usr/share/fish/vendor_completions.d/$program.fish"
        fi
    done
    install -Dm644 "$root/usr/share/doc/kubidm-unixd/copyright" "$pkgdir/usr/share/licenses/$pkgname/copyright"
}
