# Maintainer: Tokyob0t <tokyob0t.business[at]proton.me>
pkgname=puressh-bin
pkgver=0.2.10
pkgrel=1
pkgdesc="Pure-Rust SSH client and server suite (drop-in replacement for OpenSSH) - prebuilt binaries"
arch=('x86_64' 'aarch64')
url="https://github.com/KarpelesLab/puressh"
license=('MIT')
depends=('gcc-libs' 'glibc' 'pam')
optdepends=(
    'libfido2: FIDO/U2F security-key support'
    'xorg-xauth: X11 forwarding support'
)
provides=('openssh' 'puressh')
conflicts=('openssh' 'puressh')
backup=(
    'etc/pam.d/sshd'
    'etc/ssh/ssh_config'
    'etc/ssh/sshd_config'
)
install="$pkgname.install"

# Shared packaging files. The binaries are the prebuilt Linux release
# tarballs published by upstream, one per architecture.
source=(
    'sshd.service'
    'sshd@.service'
    'sshdgenkeys.service'
    'ssh-agent.service'
    'sshd_config'
    'ssh_config'
    'sshd.pam'
)
sha256sums=(
    'f5cc90c2b4792e517bb15ee2b2b56c407a2450b7034f1750848b6f529c692c72'
    'c11e0826064d951574818df2bcf25a8f8e48bec752f94efae662beaa7203ec34'
    'e933bc9db2661f42521355efec6cf2cf048e4a1cd7e39a2193cc8033df1595c5'
    '29d90bbc133f9030c64cfd29e0822eb8f2ad93c86169ceb3fe12d4569b9bc37f'
    '9bb74946052956fbf6409654bd7fc8643cbf33f5239bd7e1660cc5c00b9220de'
    '95eadabb50f4a05a900c516aebfafbb87e69c6867c2ceb2363ce654dcbbfe795'
    '633e24cbfcb045ba777d3e06d5f85dfaa06d44f4727d38c7fb2187c57498221d'
)
source_x86_64=("https://github.com/KarpelesLab/puressh/releases/download/v$pkgver/puressh-v$pkgver-linux-x86_64.tar.gz")
sha256sums_x86_64=('acad0b29aa71d123287e6da4050deb9957df8ae8ae575b967da4b46c5ba9b478')
source_aarch64=("https://github.com/KarpelesLab/puressh/releases/download/v$pkgver/puressh-v$pkgver-linux-aarch64.tar.gz")
sha256sums_aarch64=('d909940c71cee2a7b4a38d2ee7171dd66d5ae58af4996fb957012f6b819d972f')

package() {
    install -d "$pkgdir/usr/bin"
    for bin in ssh sshd sftp scp ssh-keygen ssh-agent ssh-add ssh-keyscan ssh-copy-id; do
        install -m755 "$srcdir/bin/$bin" "$pkgdir/usr/bin/$bin"
    done

    install -Dm644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"

    install -Dm644 "$srcdir/sshd_config" "$pkgdir/etc/ssh/sshd_config"
    install -Dm644 "$srcdir/ssh_config" "$pkgdir/etc/ssh/ssh_config"
    install -Dm644 "$srcdir/sshd.pam" "$pkgdir/etc/pam.d/sshd"
    install -d "$pkgdir/etc/ssh/sshd_config.d" "$pkgdir/etc/ssh/ssh_config.d"

    install -Dm644 "$srcdir/sshd.service" "$pkgdir/usr/lib/systemd/system/sshd.service"
    install -Dm644 "$srcdir/sshd@.service" "$pkgdir/usr/lib/systemd/system/sshd@.service"
    install -Dm644 "$srcdir/sshdgenkeys.service" "$pkgdir/usr/lib/systemd/system/sshdgenkeys.service"
    install -Dm644 "$srcdir/ssh-agent.service" "$pkgdir/usr/lib/systemd/user/ssh-agent.service"
}
