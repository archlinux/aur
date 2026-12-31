# Maintainer: Keith Raghubar <aur.archlinux.org.buckskin000@passmail.net>

pkgname=sysforge-git
pkgver=4.3.0.r0.g0000000  # updated dynamically by pkgver()
pkgrel=1
pkgdesc="Package health checker and AUR helper that finds and repairs what library updates break (git)"
arch=('any')
url="https://github.com/KeithRaghubar/sysforge"
license=('MIT')
depends=(
    'python>=3.11'
    'git'
    'sudo'
    'gnupg'
    'base-devel'
)
makedepends=(
    'uv'
    'python-installer'
)
optdepends=(
    'bash-completion: bash tab completions'
    'ccache: compiler cache support'
    'sccache: Rust compiler cache support'
    'uv: required for bootstrap pipeline (configure stage)'
    'zsh: zsh shell support'
    'glow: in-shell markdown rendering for docs'
    'zsh-completions: additional zsh completions'
    'clang: build packages and kernels with the LLVM profiles (pulls in llvm and compiler-rt)'
    'lld: link with -fuse-ld=lld (the LLVM and optimized profiles)'
    'mesa-utils: post-install mesa smoke check (eglinfo)'
    'vulkan-tools: post-install mesa smoke check (vulkaninfo)'
)
conflicts=('sysforge')
provides=('sysforge')
install=sysforge.install
backup=(
    'etc/sysforge/sysforge.toml'
    'etc/sysforge/profiles.toml'
    'etc/sysforge/packages.toml'
    'etc/sysforge/kernel.toml'
    'etc/sysforge/toolchain.toml'
)
source=("$pkgname::git+$url.git")
sha256sums=('SKIP')

pkgver() {
    cd "$srcdir/$pkgname"
    git describe --long --tags 2>/dev/null \
        | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g' \
        || printf "r%s.g%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

build() {
    cd "$srcdir/$pkgname"
    uv build --wheel
}

package() {
    cd "$srcdir/$pkgname"
    python -m installer --destdir="$pkgdir" dist/*.whl

    # MIT is not one of the common licenses, so the text ships with the package
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"

    # Man page
    install -Dm644 man/sysforge.1 "$pkgdir/usr/share/man/man1/sysforge.1"

    # Shell completions (bash + zsh; both shells are optdeps)
    install -Dm644 completions/sysforge.bash \
        "$pkgdir/usr/share/bash-completion/completions/sysforge"
    install -Dm644 completions/_sysforge \
        "$pkgdir/usr/share/zsh/site-functions/_sysforge"

    # Default config files
    local _conf="$pkgdir/etc/sysforge"
    install -Dm644 etc/sysforge/sysforge.toml               "$_conf/sysforge.toml"
    install -Dm644 etc/sysforge/profiles.toml               "$_conf/profiles.toml"
    install -Dm644 etc/sysforge/packages.toml               "$_conf/packages.toml"
    install -Dm644 etc/sysforge/kernel.toml                 "$_conf/kernel.toml"
    install -Dm644 etc/sysforge/toolchain.toml              "$_conf/toolchain.toml"

    # bootstrap.toml is per-host (device, hostname, passwords) — ship as an
    # example template under /usr/share so iso-install.sh can detect a true
    # prior run instead of always seeing the package-installed default.
    install -Dm644 etc/sysforge/bootstrap.toml \
        "$pkgdir/usr/share/sysforge/bootstrap.toml.example"

    # The sysforge group owns sysforge's writable runtime dirs so the
    # unprivileged build user (a member) can write state and the PGO cache
    # across runs. systemd-sysusers creates it before systemd-tmpfiles runs.
    install -Dm644 /dev/null "$pkgdir/usr/lib/sysusers.d/sysforge.conf"
    printf 'g sysforge -\n' > "$pkgdir/usr/lib/sysusers.d/sysforge.conf"

    # State directory (pipeline state, build state, logs) + sentinel subdir
    # consumed by `sysforge update` from the libalpm hooks below.
    # /var/cache/sysforge holds the regenerable PGO profdata store, written by
    # the unprivileged toolchain build. All owned root:sysforge with setgid
    # (2775) so group members can write and new subdirs inherit the group —
    # the single ownership model shared with primitives/fs_provision.py.
    install -Dm644 /dev/null "$pkgdir/usr/lib/tmpfiles.d/sysforge.conf"
    {
        printf 'd /var/lib/sysforge 2775 root sysforge -\n'
        printf 'd /var/lib/sysforge/sentinels 2775 root sysforge -\n'
        printf 'd /var/cache/sysforge 2775 root sysforge -\n'
        printf 'd /var/cache/sysforge/llvm-pgo 2775 root sysforge -\n'
    } > "$pkgdir/usr/lib/tmpfiles.d/sysforge.conf"

    # Pacman PostTransaction hooks: kernel/toolchain reminders +
    # build-state staleness signal consumed by `sysforge update`.
    install -Dm644 etc/pacman.d/hooks/sysforge-kernel.hook \
        "$pkgdir/usr/share/libalpm/hooks/sysforge-kernel.hook"
    install -Dm644 etc/pacman.d/hooks/sysforge-toolchain.hook \
        "$pkgdir/usr/share/libalpm/hooks/sysforge-toolchain.hook"
    install -Dm644 etc/pacman.d/hooks/sysforge-buildstate.hook \
        "$pkgdir/usr/share/libalpm/hooks/sysforge-buildstate.hook"
    install -Dm644 etc/pacman.d/hooks/sysforge-artifacts.hook \
        "$pkgdir/usr/share/libalpm/hooks/sysforge-artifacts.hook"
    install -Dm644 etc/pacman.d/hooks/sysforge-linkage.hook \
        "$pkgdir/usr/share/libalpm/hooks/sysforge-linkage.hook"
    install -Dm755 tools/pacman-hook-helper.sh \
        "$pkgdir/usr/lib/sysforge/pacman-hook-helper.sh"

    # Desktop notification for what the linkage hook finds. The two units users
    # need are enabled for everyone; [repair] notify = "off" turns them off.
    install -Dm644 etc/systemd/user/sysforge-notify.path \
        "$pkgdir/usr/lib/systemd/user/sysforge-notify.path"
    install -Dm644 etc/systemd/user/sysforge-notify.service \
        "$pkgdir/usr/lib/systemd/user/sysforge-notify.service"
    install -Dm644 etc/systemd/user/sysforge-notify-login.service \
        "$pkgdir/usr/lib/systemd/user/sysforge-notify-login.service"
    install -Dm644 etc/systemd/user/sysforge-prepare.service \
        "$pkgdir/usr/lib/systemd/user/sysforge-prepare.service"
    install -Dm755 tools/notify-helper.sh "$pkgdir/usr/lib/sysforge/notify-helper.sh"
    install -d "$pkgdir/usr/lib/systemd/user/default.target.wants"
    ln -s ../sysforge-notify.path ../sysforge-notify-login.service \
        "$pkgdir/usr/lib/systemd/user/default.target.wants/"
}
