# Maintainer: Aaron Bockelie <aaronsb@gmail.com>
#
# Everything vtium ships, in one package to install: a metapackage that
# depends on the console, vtium, and on vtium-fonts, the rest of vtium's
# catalog of font sets and the fonts they draw with. vtium depends on
# vtium-terminfo, so the terminfo entry comes with it. The package builds
# nothing and installs no file of its own, so it has no source, checks no
# tag's signature and needs no allowed_signers. kbd and kmscon-terminfo stay
# optional dependencies of vtium, which names them, and vtium-full does not
# depend on them.
#
# The recipe is a release recipe: it sets _tag, so bump-release moves its
# _tag, pkgver and pkgrel with those of vtium, vtium-fonts and the others,
# and its version is the release's. Each dependency asks for at least that
# version, through ${pkgver}, which makepkg --printsrcinfo writes out as the
# version in .SRCINFO. So an upgrade of vtium-full brings vtium and
# vtium-fonts up to its release, and AUR helpers that read .SRCINFO resolve
# vtium-full to the vtium and vtium-fonts of the same release. The
# dependencies ask for at least the version rather than exactly it, so that
# nothing holds vtium back: a newer vtium-git, or a vtium that the AUR moves
# before vtium-full, still meets them, and pacman never refuses to upgrade
# vtium for vtium-full's sake. vtium-git and the minspec consoles provide
# vtium at their own version and conflict with vtium, so each of them meets
# the dependency on vtium too. On a machine with none of them, pacman and
# AUR helpers install the package named vtium.
#
# pkgver is the tag without its v and without the hyphen before a
# pre-release: v0.1.0-alpha.1 is 0.1.0alpha.1, which pacman sorts before
# 0.1.0 (vercmp).

pkgname=vtium-full
_tag=v0.1.0-alpha.15.1
pkgver=0.1.0alpha.15.1
pkgrel=1
pkgdesc='Terminal for the Linux console, drawn through KMS/DRM: everything vtium ships, the console with its whole catalog of font sets and fonts'
arch=('any')
url='https://github.com/vtium/vtium'
# The recipe is MIT, as the other recipes are; the package holds no file.
license=('MIT')
depends=("vtium>=${pkgver}" "vtium-fonts>=${pkgver}")

package() {
  :
}
