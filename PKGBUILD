# Maintainer: Ryan Kes <alias+aur@ryankes.eu>
#
# Binary package: the release job already produces a Bun-compiled,
# self-contained Linux binary per arch (see
# openspec/changes/archive/2026-09-01-add-os-packaging/design.md)
# and this just places it, plus the man
# page. No build() step, no makedepends -- there is nothing to compile.
#
# source= points at github.com release assets, never the internal forge
# -- that instance returns a 404 on anonymous fetches even for public
# repos, confirmed on the now-archived scaffold-arch-package.
pkgname=washy-washy-cli-bin
pkgver=4.0.6
pkgrel=1
pkgdesc="Turns a JSON chart of laundry piles into a phone PDF and a printable PDF"
arch=('x86_64' 'aarch64')
url="https://github.com/alrayyes/washy-washy-cli"
license=('GPL-3.0-or-later')
provides=('washy-washy-cli')
conflicts=('washy-washy-cli')
# namcap wants glibc declared explicitly even though it's always present
# on Arch -- it detected the binary's real dynamic dependencies directly
# (confirmed via ldd: libc, libpthread, libdl, libm, the dynamic linker --
# nothing else, since the release job builds with Bun's official install,
# never a distro-repackaged one; see design.md for why that distinction
# turned out to matter).
depends=('glibc')
# makepkg's default tidy pass runs `strip` on every binary it packages.
# That corrupts a `bun build --compile` executable -- confirmed directly:
# a stripped copy still ran, but silently fell back to Bun's own CLI menu
# instead of the embedded script's output, for every argument tried
# including --help. !debug skips gdb-add-index for the same binary,
# which only ever logged "No debugging symbols" noise, never usefully.
# The remaining namcap warnings (unstripped, lacks PIE/RELRO, "unused"
# libc/libpthread/libdl) are all consequences of packaging someone else's
# prebuilt binary rather than compiling from source here -- there's no
# LDFLAGS this PKGBUILD controls, and unstripped is the point, not an
# oversight.
options=(!strip !debug)
# The man page's local name carries $pkgver too, same as the binary's --
# without it, makepkg's source cache (paru: ~/.cache/paru/clone/<pkg>) keeps
# reusing a prior version's already-downloaded washy-washy-cli.1.gz on a
# version bump instead of fetching the new one, since the filename never
# changed -- the stale file then fails checksum against the new PKGBUILD's
# sha256sums entry. Confirmed live: see #183.
source_x86_64=(
  "washy-washy-cli-$pkgver-$CARCH::https://github.com/alrayyes/washy-washy-cli/releases/download/v$pkgver/washy-washy-cli-linux-x64"
  "washy-washy-cli-$pkgver.1.gz::https://github.com/alrayyes/washy-washy-cli/releases/download/v$pkgver/washy-washy-cli.1.gz"
)
source_aarch64=(
  "washy-washy-cli-$pkgver-$CARCH::https://github.com/alrayyes/washy-washy-cli/releases/download/v$pkgver/washy-washy-cli-linux-arm64"
  "washy-washy-cli-$pkgver.1.gz::https://github.com/alrayyes/washy-washy-cli/releases/download/v$pkgver/washy-washy-cli.1.gz"
)
# Real checksums are filled in by scripts/publish-aur.sh, computed by
# hand per architecture against that release's actual assets -- these
# are placeholders until the first tagged release exists to compute them
# against. Not updpkgsums: it resolves $CARCH from the machine running
# it, so a single-arch runner can only ever correctly checksum its own
# arch. See rules/packaging.md.
sha256sums_x86_64=('9d51061fa55095b45e932901e594385c49729869e3378bf630b7fc9e5de839ad'
                    'c43cc33d4a1eb8284d380a9a6a8aeacb5d71c4028909f25c0fc42bcf7ea04114')
sha256sums_aarch64=('acdc9e4260c4a43c8852be68fdd34548e3b54c22b442f4089eec41222df04818'
                    'c43cc33d4a1eb8284d380a9a6a8aeacb5d71c4028909f25c0fc42bcf7ea04114')

# No LICENSE install: this PKGBUILD lives alone in the AUR git repo, with
# nothing else from the upstream checkout beside it, and it isn't in
# `source=` either -- `license=()` plus `url=` above is what AUR expects
# for that case.
package() {
  install -Dm755 "washy-washy-cli-$pkgver-$CARCH" "$pkgdir/usr/bin/washy-washy-cli"
  install -Dm644 "washy-washy-cli-$pkgver.1.gz" "$pkgdir/usr/share/man/man1/washy-washy-cli.1.gz"
}
