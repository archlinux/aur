#
# Arch Linux PKGBUILD for dns_tools 
# This builds the latest release tag.
# git HEAD is also well tested.
#
# Maintainer: Gene C <arch@sapience.com>
# Contributor: 
# 
pkgname='dns_tools'
pkgdesc='DNSSEC Tools (aka dnssec made easy)'
_gitname='dns_tools'

pkgver="6.1.0"
pkgrel=1
url="https://github.com/gene-git/dns_tools"

arch=(any)
license=(GPL-2.0-or-later)

#
# NB: We actually need 1 or more of (ldns, bind, dnst) - but there is no 
# way to achieve this with current makepkg tooling. So we keep ldns
# a required since it has been required in earlier versions and made the 
# other 2 optional dependencies.
#
depends=(
    bash
    ldns
    'python>=3.14' 
    python-cryptography
    python-dnspython
    'python-lockmgr>=2.4'
    python-pyconcurrent
    python-rich
    python-rich-argparse
    python-ruamel-yaml
)
optdepends=(
    'dnst: alternative and successor to ldns'
    'bind: alternative to ldns'
)

makedepends=(
    git
    meson
    rsync
)
checkdepends=(
    python-pytest
    python-pytest-asyncio
)

_mkpkg_depends=(
    'python>minor'
    ldns
    python-lockmgr
    python-dnspython
)

#
# Verifying Signed Tag
#   Add arch@sapience.com key to keyring then use the source line with "?signed"
#   Key available via keys/pgp, WKD or dowload from https://www.sapience.com/tech
#   Note that upstream release procedure requires every tagged release have new tag
#
validpgpkeys=( '7CCA1BA66669F3273DB52678E5B81343AB9809E1')   # Gene C

#source=("git+https://github.com/gene-git/${_gitname}#tag=${pkgver}?signed")
source=("git+https://github.com/gene-git/${_gitname}#tag=${pkgver}")
sha512sums=('40c798542c14fff857fef78573b5c985fb473097a738acb40ecd49a1ab3387d265af96b199c653268f66942170653afe8eba18e917221a17843f1b85c475d93b')

build() {
    cd "${_gitname}"

    ./scripts/do-build
}

check() {
    cd "${_gitname}"
    ./scripts/run-tests
}

package() {
    cd "${_gitname}"
    ./scripts/do-install ${pkgdir}
}
# vim:set ts=4 sts=4 sw=4 et:
