# Maintainer: mfw <espadonne@outlook.com>

pkgname=wolf-lang-bin
_pkgname=wolf-lang
pkgver=0.2.50
pkgrel=1
pkgdesc='The wolf systems language: the wolfgang compiler, its runtime and the C importer (release archive)'
arch=('x86_64' 'aarch64')
url='https://github.com/wolffe-lang/wolf-lang'
license=('GPL-3.0-or-later')
# `sh` runs the /usr/bin/wolf exec script; `cc` (gcc) links every
# program `wolf build` produces, so gcc is a runtime dependency.
# Both release archives are gated on GLIBC 2.35; Arch meets that floor.
depends=('sh' 'gcc' 'gcc-libs' 'glibc')
optdepends=(
    'lld: faster linking — wolf prefers ld.lld and says so when it is absent'
    'clang: for `import c` beyond the headers gcc ships'
    'lupin-bin: the reference interpreter wolf is differentially tested against'
)
provides=("wolf-lang=$pkgver")
# `wolf` is Return to Castle Wolfenstein in the AUR and installs
# /usr/bin/wolf. The compiler's command name is `wolf` by decree (D38),
# so the collision is real and is declared rather than discovered.
conflicts=('wolf-lang' 'wolf')
install=wolf-lang-bin.install
# A -bin package redistributes the release's own bytes. makepkg would
# otherwise re-strip them (makepkg's tidy step does touch libwolf_rt.a)
# and split a debug package out of a binary with no sources,
# which namcap flagged as dangling .build-id symlinks. Both off.
options=('!strip' '!debug')
# The archives the release publishes, byte for byte. These are the same
# files the release page hands a human, so the D57 stamp inside them is
# the release job's own — `wolf --version` prints the bare version with
# no `+dev` suffix, which a from-tarball rebuild could not manage.
source_x86_64=("$_pkgname-$pkgver-x86_64.tar.gz::$url/releases/download/v$pkgver/wolf-$pkgver-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("$_pkgname-$pkgver-aarch64.tar.gz::$url/releases/download/v$pkgver/wolf-$pkgver-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('20db0e27e79d825d08c262cebbca6e9d3272ca9c41bfab53cd735abc240cc6f2')
sha256sums_aarch64=('30ec10f54c922e83d97e50bee351d366acc137b7ae535d2e60d4e01634b082c1')

package() {
    local _triple
    case "$CARCH" in
        x86_64)  _triple=x86_64-unknown-linux-gnu ;;
        aarch64) _triple=aarch64-unknown-linux-gnu ;;
    esac
    cd "wolf-$pkgver-$_triple"

    # `wolf` locates libwolf_rt.a strictly beside the running binary
    # (std::env::current_exe, no PATH fallback) and the importer worker
    # beside it or on PATH. A symlink in /usr/bin does NOT do it — on
    # macOS current_exe returns the symlink and the lookup misses, and
    # relying on Linux's /proc/self/exe resolving it is a platform
    # accident. The three files stay together and /usr/bin/wolf execs
    # into them, which replaces the process image so current_exe is the
    # real path on every host.
    install -Dm755 wolf "$pkgdir/usr/lib/$_pkgname/wolf"
    install -Dm755 wolf-cimport-worker "$pkgdir/usr/lib/$_pkgname/wolf-cimport-worker"
    install -Dm644 libwolf_rt.a "$pkgdir/usr/lib/$_pkgname/libwolf_rt.a"
    # 0.2.24 (kw12): every release archive carries the freestanding
    # runtime, which `wolf build --target x86_64-unknown-none` finds beside
    # the binary.
    install -Dm644 libwolf_rt_none.a "$pkgdir/usr/lib/$_pkgname/libwolf_rt_none.a"
    # 0.2.27 (s204, ruling #59): every release archive carries wolf-std as
    # `std/` (with std/STD-REV and its licenses). `wolf` reads the `std`
    # directory beside the real binary as its default std root, so the
    # tree goes where the binary is. cp -a keeps the archive's modes; the
    # tree is files and directories only (dist refuses anything else).
    cp -a std "$pkgdir/usr/lib/$_pkgname/std"

    install -dm755 "$pkgdir/usr/bin"
    printf '#!/bin/sh\nexec /usr/lib/%s/wolf "$@"\n' "$_pkgname" > "$pkgdir/usr/bin/wolf"
    chmod 755 "$pkgdir/usr/bin/wolf"

    install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm644 RUNTIME-NOTICES "$pkgdir/usr/share/licenses/$pkgname/RUNTIME-NOTICES"
    install -Dm644 THIRD-PARTY-NOTICES "$pkgdir/usr/share/licenses/$pkgname/THIRD-PARTY-NOTICES"
    install -Dm644 START-FILE-NOTICES "$pkgdir/usr/share/licenses/$pkgname/START-FILE-NOTICES"
    # The runtime library carries a linking exception: programs compiled
    # with wolf are the author's, under any license they choose.
    install -Dm644 LICENSE-EXCEPTION "$pkgdir/usr/share/licenses/$pkgname/LICENSE-EXCEPTION"
}
