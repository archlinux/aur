# Maintainer: Haven Software <havensoftware@zohomail.com>
# Contributor: Johannes Löthberg <johannes@kyriasis.com>
# Contributor: Alexander Epaneshnikov <alex19ep@archlinux.org>
# Contributor: Ivan Shapovalov <intelfx@intelfx.name>

# Synaxis Arch Linux package, built from a Synaxis release tag. Adapted from
# Arch Linux's matrix-synapse PKGBUILD (0BSD, see LICENSE-0BSD). Published on
# the AUR as "synaxis", with synaxis-bin and synaxis-git next to it
# (packaging/arch-bin, packaging/arch-git).
#
# Version: our own number, then the Synapse release it is based on (SYNAXIS.md,
# "Versioning"). Bump both with every release; the build checks that they match
# the code. The release workflow (.github/workflows/synaxis-release.yml) builds
# this file from the release tag.

pkgname=synaxis
_synaxisver=0.2.0
_synapsever=1.167.0
pkgver=${_synaxisver}+synapse.${_synapsever}
pkgrel=1
pkgdesc="Matrix homeserver serving several server names from one deployment, a fork of Synapse"
url="https://github.com/Haven-Organization/synaxis"
provides=("matrix-synapse=$_synapsever")
conflicts=('matrix-synapse')
# Set SYNAXIS_REPO to build from another clone (a path or URL).
_repo=${SYNAXIS_REPO:-https://github.com/Haven-Organization/synaxis.git}
arch=('x86_64')
license=('AGPL-3.0-or-later')
depends=(
  glibc
  libgcc
  libwebp
  python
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
makedepends=(
  git
  python-build
  python-installer
  python-maturin
  python-poetry-core
  python-wheel
)
checkdepends=(
  postgresql
  python-authlib
  python-hiredis
  python-lxml
  python-parameterized
  python-pip
  python-pyicu
  python-pyjwt
  python-txredisapi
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
options=(!lto)
install=synapse.install
source=(
  "$pkgname::git+$_repo#tag=synaxis-v$pkgver"
  generic_worker.yaml.example
  synapse.service
  synapse.target
  synapse-worker@.service
  sysusers-synapse.conf
  tmpfiles-synapse.conf
  override-hardened.conf
)
sha256sums=('SKIP'
            'f67334856609997eac26939d77cfc520e78e98d3755543ab730d83a0f362a35e'
            '74af0bc2f57e5ced1a44f2438922d420cbb7defedae784cac02ef125f276a2ed'
            '408527271e1250beb20531f140b91201ed464e42f7eb3f47f02967a2ac23a661'
            'c9657c201ad89985c8c915bfa0ea7517a412071736b4d9545d8f6474fddc44e2'
            '574175c27a4f07d4ce6a676d86b697c82c36b796442d0955881da588b6f4bb65'
            '65588c8c64dfb84cab831cd8d028a295d753cf7322dd63053e8488466047b45f'
            '086a7e95235afac128df9d2ea981e3c50d08e08c9132087063bb354bc9063d93')

prepare() {
  cd $pkgname

  # Work around xmlschema + zope.interface incompatibility (FS#1 python-xmlschema)
  sed -i 's/except ImportError:/except (ImportError, AttributeError):/' tests/handlers/test_saml.py

  # Upstream tests against authlib 1.6; with authlib 1.8 an integer "sub" claim is rejected
  echo 'OidcHandlerTestCase.test_map_userinfo_to_user.skip = "fails with authlib 1.8"' >> tests/handlers/test_oidc.py

  # The version in the code must match the package's
  grep -qx "SYNAXIS_VERSION = \"$_synaxisver\"" synapse/util/synaxis_version.py ||
    { echo "SYNAXIS_VERSION does not match _synaxisver=$_synaxisver" >&2; return 1; }
  grep -qx "version = \"$_synapsever\"" pyproject.toml ||
    { echo "pyproject.toml version does not match _synapsever=$_synapsever" >&2; return 1; }
}

build() {
  cd $pkgname
  python -m build --wheel --no-isolation
}

check() {
  cd $pkgname
  local python_version=$(python -c 'import sys; print("".join(map(str, sys.version_info[:2])))')
  python -m venv --system-site-packages test-env
  test-env/bin/python -m installer dist/*.whl
  pushd target/release
  ln -sv ../../tests .
  PYTHONPATH="$PWD" PATH="../../test-env/bin:$PATH" ../../test-env/bin/python -m twisted.trial -j$(nproc) tests
  rm -r tests _trial_temp
  popd
}

package() {
  cd $pkgname
  python -m installer --destdir="$pkgdir" dist/*.whl

  install -vdm755 -o 198 -g 198 "$pkgdir"/etc/synapse
  install -vDm644 contrib/systemd/log_config.yaml "$pkgdir"/etc/synapse/log_config.yaml
  install -vDm644 "$srcdir"/generic_worker.yaml.example "$pkgdir"/etc/synapse/workers/generic_worker.yaml.example

  install -vDm644 "$srcdir/override-hardened.conf" -t "$pkgdir/usr/lib/systemd/system/synapse.service.d"
  install -vDm644 "$srcdir/override-hardened.conf" -t "$pkgdir/usr/lib/systemd/system/synapse-worker@.service.d"
  install -vDm644 -t "$pkgdir"/usr/lib/systemd/system/ "$srcdir"/synapse{,-worker@}.service "$srcdir"/synapse.target
  install -vDm644 "$srcdir"/sysusers-synapse.conf "$pkgdir"/usr/lib/sysusers.d/synapse.conf
  install -vDm644 "$srcdir"/tmpfiles-synapse.conf "$pkgdir"/usr/lib/tmpfiles.d/synapse.conf
}
