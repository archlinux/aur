# Maintainer: Pando85 <pando855@gmail.com>
# Written by scripts/aur-package.py in https://github.com/pando85/kubidm. Do not change it in the AUR.

pkgname=kubidm-clients-bin
pkgver=1.13.0rc7
pkgrel=1
_version=1.13.0-rc.7
pkgdesc='Command line client of the Kubidm identity management server (release binary)'
arch=('x86_64' 'aarch64')
url='https://github.com/pando85/kubidm'
license=('MPL-2.0')
depends=('glibc' 'gcc-libs' 'systemd-libs')
# It also installs the command "kanidm".
provides=("kubidm-clients=$pkgver" 'kanidm-clients')
conflicts=('kubidm-clients' 'kanidm-clients')
options=('!debug')
source_x86_64=("$url/releases/download/v$_version/kubidm-$_version-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("$url/releases/download/v$_version/kubidm-$_version-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('a91977b3fceeb2598950f7627d62c164bd44571582d5ae27c21a484009450c34')
sha256sums_aarch64=('d06fe43d5f76d1739f58606898f0e28a5bf60df64d0d7fab583e70deb1411f8b')

package() {
    cd "kubidm-$_version-$CARCH-unknown-linux-gnu"
    install -Dm755 kubidm "$pkgdir/usr/bin/kubidm"
    ln -s kubidm "$pkgdir/usr/bin/kanidm"
    install -Dm644 LICENSE.md "$pkgdir/usr/share/licenses/$pkgname/LICENSE.md"

    # The archives of releases up to 1.13.0-rc.5 have no completions and no sample configuration.
    if [[ -f completions/kubidm.bash ]]; then
        install -Dm644 completions/kubidm.bash "$pkgdir/usr/share/bash-completion/completions/kubidm"
    fi
    if [[ -f completions/_kubidm ]]; then
        install -Dm644 completions/_kubidm "$pkgdir/usr/share/zsh/site-functions/_kubidm"
    fi
    if [[ -f completions/kubidm.fish ]]; then
        install -Dm644 completions/kubidm.fish "$pkgdir/usr/share/fish/vendor_completions.d/kubidm.fish"
    fi
    if [[ -f config ]]; then
        # A sample only. A file in /etc/kubidm would hide the /etc/kanidm/config of a host that moves over.
        install -Dm644 config "$pkgdir/usr/share/kubidm/config"
    fi
}
