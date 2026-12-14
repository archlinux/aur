# Maintainer: Tokyob0t <tokyob0t.business[at]proton.me>

pkgname=puressh-git
_pkgname=puressh
pkgver=0.2.10.r726.e565b5c
pkgrel=1
pkgdesc="Pure-Rust SSH client and server suite (drop-in replacement for OpenSSH) - git version"
arch=('x86_64' 'aarch64')
url="https://github.com/KarpelesLab/puressh"
license=('MIT')
depends=('gcc-libs' 'glibc' 'pam')
makedepends=('cargo' 'git' 'rust')
optdepends=(
    'libfido2: FIDO/U2F security-key support'
    'xorg-xauth: X11 forwarding support'
)
provides=('openssh' 'puressh')
conflicts=('openssh' 'puressh' 'puressh-bin')
backup=(
    'etc/pam.d/sshd'
    'etc/ssh/ssh_config'
    'etc/ssh/sshd_config'
)
install="$pkgname.install"
# Upstream does not track Cargo.lock, so --locked cannot be used here.
# /etc/ssh/moduli is deliberately not shipped: it is ~658 KiB and exceeds
# AUR's per-blob size limit. Modern and post-quantum key exchanges are
# unaffected; diffie-hellman-group-exchange-* needs a ModuliFile supplied by
# the administrator (see ssh-keygen -M generate / -M screen).
source=(
    'git+https://github.com/KarpelesLab/puressh.git'
    'sshd.service'
    'sshd@.service'
    'sshdgenkeys.service'
    'ssh-agent.service'
    'sshd_config'
    'ssh_config'
    'sshd.pam'
)
sha256sums=(
    'SKIP'
    'f5cc90c2b4792e517bb15ee2b2b56c407a2450b7034f1750848b6f529c692c72'
    'c11e0826064d951574818df2bcf25a8f8e48bec752f94efae662beaa7203ec34'
    'e933bc9db2661f42521355efec6cf2cf048e4a1cd7e39a2193cc8033df1595c5'
    '29d90bbc133f9030c64cfd29e0822eb8f2ad93c86169ceb3fe12d4569b9bc37f'
    '9bb74946052956fbf6409654bd7fc8643cbf33f5239bd7e1660cc5c00b9220de'
    '95eadabb50f4a05a900c516aebfafbb87e69c6867c2ceb2363ce654dcbbfe795'
    '633e24cbfcb045ba777d3e06d5f85dfaa06d44f4727d38c7fb2187c57498221d'
)

pkgver() {
    cd "$srcdir/$_pkgname"

    printf "%s.r%s.%s" \
        "$(sed -n 's/^version = "\(.*\)"/\1/p' Cargo.toml)" \
        "$(git rev-list --count HEAD)" \
        "$(git rev-parse --short=7 HEAD)"
}

build() {
    cd "$srcdir/$_pkgname"
    export CARGO_HOME="$srcdir/cargo"
    cargo build --release --features server,pam,agent
}

package() {
    cd "$srcdir/$_pkgname"

    # Client and server binaries, all named as their OpenSSH counterparts.
    install -d "$pkgdir/usr/bin"
    for bin in ssh sshd sftp scp ssh-keygen ssh-agent ssh-add ssh-keyscan; do
        install -m755 "target/release/$bin" "$pkgdir/usr/bin/$bin"
    done
    install -m755 scripts/ssh-copy-id "$pkgdir/usr/bin/ssh-copy-id"

    # Licenses.
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"

    # Configuration (all three are in backup=).
    install -Dm644 "$srcdir/sshd_config" "$pkgdir/etc/ssh/sshd_config"
    install -Dm644 "$srcdir/ssh_config" "$pkgdir/etc/ssh/ssh_config"
    install -Dm644 "$srcdir/sshd.pam" "$pkgdir/etc/pam.d/sshd"
    install -d "$pkgdir/etc/ssh/sshd_config.d" "$pkgdir/etc/ssh/ssh_config.d"

    # systemd units.
    install -Dm644 "$srcdir/sshd.service" "$pkgdir/usr/lib/systemd/system/sshd.service"
    install -Dm644 "$srcdir/sshd@.service" "$pkgdir/usr/lib/systemd/system/sshd@.service"
    install -Dm644 "$srcdir/sshdgenkeys.service" "$pkgdir/usr/lib/systemd/system/sshdgenkeys.service"
    install -Dm644 "$srcdir/ssh-agent.service" "$pkgdir/usr/lib/systemd/user/ssh-agent.service"
}
