# Maintainer: Haven Software <havensoftware@zohomail.com>
# Contributor: Johannes Löthberg <johannes@kyriasis.com>
# Contributor: Alexander Epaneshnikov <alex19ep@archlinux.org>
# Contributor: Ivan Shapovalov <intelfx@intelfx.name>

# Synaxis from the Arch Linux package attached to each GitHub release, built
# there by packaging/arch. Lives in the Synaxis repo as packaging/arch-bin.
#
# When a release is published, the "Synaxis AUR release" workflow fills in
# _synaxisver, _synapsever, _relpkgrel (the release package's pkgrel), _python
# (the Python it was built for), pkgrel (= _relpkgrel) and sha256sums from the
# release's own files, and pushes the result to the AUR. The values here are
# those of the latest release.
#
# The release package is built for one Python version: it needs a rebuilt
# release when Arch moves to a new Python.

pkgname=synaxis-bin
_synaxisver=0.2.0
_synapsever=1.167.0
_relpkgrel=1
_python=3.14
pkgver=${_synaxisver}+synapse.${_synapsever}
pkgrel=1
pkgdesc="Matrix homeserver serving several server names from one deployment, a fork of Synapse (prebuilt)"
url="https://github.com/Haven-Organization/synaxis"
provides=("synaxis=$pkgver" "matrix-synapse=$_synapsever")
conflicts=('synaxis' 'matrix-synapse')
arch=('x86_64')
license=('AGPL-3.0-or-later')
depends=(
  glibc
  libgcc
  libwebp
  "python>=$_python"
  "python<${_python%.*}.$(( ${_python#*.} + 1 ))"
  python-attrs
  python-bcrypt
  python-beautifulsoup4
  python-bleach
  python-canonicaljson
  python-idna
  python-ijson
  python-immutabledict
  python-jinja
  python-jsonschema
  python-matrix-common
  python-msgpack
  python-netaddr
  python-phonenumbers
  python-pillow
  python-prometheus_client
  python-pyasn1
  python-pyasn1-modules
  python-pydantic
  python-pymacaroons
  python-pynacl
  python-pyopenssl
  python-pyparsing
  python-pyrsistent
  python-pysaml2
  python-python-multipart
  python-service-identity
  python-signedjson
  python-sortedcontainers
  python-systemd
  python-treq
  python-twisted
  python-typing_extensions
  python-unpaddedbase64
  python-yaml
  systemd
)
optdepends=(
  'perl: sync_room_to_group.pl'
  'python-psycopg2: PostgreSQL support'
  'python-lxml: URL previewing'
  'python-psutil: metrics'
  'python-pyjwt: jwt'
  'python-txredisapi: redis'
  'python-hiredis'
  'python-pyicu: Improve user search for international display names'
  'python-authlib: OpenID SSO support'
)
backup=(
 etc/synapse/log_config.yaml
)
options=('!strip' '!debug')
install=synapse.install
_file="synaxis-$pkgver-$_relpkgrel-x86_64.pkg.tar.zst"
source=("$_file::https://github.com/Haven-Organization/synaxis/releases/download/synaxis-v$pkgver/$_file")
noextract=("$_file")
sha256sums=('bfe2c2ee97372be89a10796193eeb6e9b77e01b063f69eb6a03ceeebf058c687')

package() {
  # The release file is itself a pacman package: take its files, and let
  # makepkg write the metadata from this PKGBUILD.
  bsdtar -xpf "$srcdir/$_file" -C "$pkgdir" \
    --exclude .PKGINFO --exclude .BUILDINFO --exclude .MTREE --exclude .INSTALL
}
