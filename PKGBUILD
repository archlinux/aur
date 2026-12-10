# Maintainer: Aaron Bockelie <aaronsb@gmail.com>
#
# vtium's terminfo entry, xterm-vtium, built from a release tag (ADR-1500
# D3, D8). Every console package from a release tag depends on it, and a
# machine that reaches a vtium console over ssh, with no console package
# installed, installs it alone so that programs there read the entry that
# TERM=xterm-vtium names. No package ships an entry named kmscon: the
# kmscon-terminfo package keeps that name. The maintainer signs the tag with
# the SSH key in allowed_signers, and prepare() checks the tag's
# signature against that file before it builds.
#
# pkgver is the tag without its v and without the hyphen before a
# pre-release: v0.1.0-alpha.1 is 0.1.0alpha.1, which pacman sorts before
# 0.1.0 (vercmp).

pkgname=vtium-terminfo
_tag=v0.1.0-alpha.15.1
pkgver=0.1.0alpha.15.1
pkgrel=1
pkgdesc='The terminfo entry xterm-vtium, for sessions in vtium'
arch=('any')
url='https://github.com/vtium/vtium'
license=('MIT')
makedepends=('git' 'openssh' 'ncurses')
source=("vtium::git+https://github.com/vtium/vtium.git#tag=${_tag}"
        'allowed_signers')
sha256sums=('SKIP'
            'b78fdfa9ffe47c73062cbe69f711c350f20fe5a5847e1f6efd6f4670eddbfaa8')

# The maintainer signs each release tag with the SSH key in allowed_signers,
# which the source lists, so makepkg checks its SHA-256 and links it into
# $srcdir. _check_signature stops the build unless the tag carries an SSH
# signature that git verifies against that file alone, by a key the file
# names for the namespace git. makepkg checks only PGP signatures, so the
# source carries no ?signed. git checks the signature with ssh-keygen, from
# openssh. The file sits beside the PKGBUILD, because the AUR refuses a
# keys/ directory that holds anything but PGP keys in keys/pgp/.
_check_signature() {
  local tag
  if ! tag=$(git -C "$srcdir/vtium" cat-file tag "$_tag") ||
    ! grep -qxF -- '-----BEGIN SSH SIGNATURE-----' <<<"$tag"; then
    printf 'The tag %s carries no SSH signature.\n' "$_tag" >&2
    return 1
  fi
  git -C "$srcdir/vtium" -c gpg.ssh.allowedSignersFile="$srcdir/allowed_signers" \
    -c gpg.minTrustLevel=fully verify-tag "$_tag"
}

prepare() {
  _check_signature
}

# Everything below is the same in vtium-terminfo-git/PKGBUILD and
# vtium-terminfo/PKGBUILD; aur-publish refuses a package whose copy differs
# from the other's.

# vtium's Makefile compiles the entry with tic under its name xterm-vtium
# and stages it with LICENSE, so which file goes where lives in vtium's
# tree (ADR-1500 D1, D3). make install-terminfo builds no console, so the
# package needs no cargo.
# The recipe installs COPYING beside LICENSE itself, so that a package built
# from a tag whose make install stages LICENSE alone still carries COPYING:
# the notices for the authors and the third-party code and data vtium
# builds in.
package() {
  make -C "$srcdir/vtium" PREFIX=/usr install-terminfo \
    DESTDIR="$pkgdir" PKGNAME="$pkgname"
  install -Dm644 -t "$pkgdir/usr/share/licenses/$pkgname" "$srcdir/vtium/COPYING"
}
