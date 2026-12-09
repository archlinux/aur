# Maintainer: Yoann Laissus <yoann.laissus@gmail.com>
# Contributor: George Rawlinson <grawlinson@archlinux.org>
# Contributor: Felix Yan <felixonmars@archlinux.org>
# Contributor: Gordian Edenhofer <gordian.edenhofer[at]yahoo[dot]de>

pkgbase=certbot-isolated
pkgname=(
  python-acme-isolated
  certbot-isolated
  certbot-dns-ovh-isolated
)
pkgver=5.11.0
pkgrel=1
pkgdesc='An ACME client - version with isolated dns-lexicon to avoid conflict with python-lexicon'
arch=(any)
license=(Apache-2.0)
url='https://certbot.eff.org'
# Union of the runtime deps: makepkg only resolves the global arrays at build
# time, per-package overrides live in the package_*() functions below.
depends=(
  ca-certificates
  python
  python-configargparse
  python-configobj
  python-cryptography
  python-distro
  python-josepy
  python-parsedatetime
  python-pyopenssl
  python-pyrfc3339
  python-requests
  dns-lexicon-isolated
)
makedepends=(
  git
  python-build
  python-installer
  python-wheel
  python-setuptools
  python-sphinx
  python-sphinx_rtd_theme
)
checkdepends=(
  python-pytest
  # dependencies for certbot[nginx,apache]
  # all code from certbot-{nginx,apache} moved into certbot as of v5.5.0
  python-augeas
  python-pyparsing
)
# git repository is used because certbot is a huge monorepo and it's easier to
# share the entire repository across all certbot related packages than a few
# hundred tarballs.
_repo='github.com-certbot-certbot'
source=(
  "$_repo::git+https://github.com/certbot/certbot#tag=v$pkgver"
  tmpfiles.conf
  certbot-renew.service
  certbot-renew.timer
)
sha512sums=('5e43543691741ce83c563c0bdabcc08c1565762104882e66bc9f9852ec7bd306d404e5dbe549c8c7b33b7f70b551cb0269386bbd6bad395d6337cc0332c9921e'
            'fbb7bb4591876aeb2e118c3f3fc8ff507b6a3127de0f921c689e1d74c70320b4f2b8bf05b488ec4f714259701f1ac54e64a9f6181475da6bd6d1e3da3a602217'
            'ad639f33201089d5531d1b1dcd163e2f85bd84a6a9aa233bb04f1f86b34a4f9afa4aed274a27cc89a0664150e80af31742d425923015d585b781a8b139cb8954'
            '471d371de385daf18f58a2e4eaed74f0d2d9931beb74ee28481ffb17ce4e4450752c135b920b6efd17a16f84f99fe38b69e6602e230ba09059f85390b08aaba1')
b2sums=('07100ada0c7e55a881d85fcf15cd7aec2daaea6d72c756a7787f1b23e14b832cd763e38d569562da1b64f461fffca3220a88f3d3f5c8a46e578846d0b9341300'
        '7d2c26a9953d3b5a899053bdd7bd77051c67abe6480af2bfaaee06f20a399b0b4ccccc0af35cfe9e6d2b1fc833dbff928ba46771a9127720073dda29aef9a2e0'
        '773be7c45aaf84b79b260053dd4555be1b913238f680cf2c816e20d585db21c11ff41c985915ab0804bb3bc78af2e1e09133ed3b04e276e6379f63e9522064c1'
        'a75e09a662be6ce1bc533c39bea8ecfd6c0feb3f0066db854de701c1af71534bca750ef5b50826446708823564945aac887649225d15a347efd864dd1e1a8e81')

prepare() {
  cd "$_repo/certbot"

  # use the isolated dns-lexicon module name
  find . -type f -name '*.py' -exec sed -i \
      -e 's/\bfrom lexicon\b/from dns_lexicon/g' \
      -e 's/\bimport lexicon\b/import dns_lexicon/g' \
      {} +
}

build() {
  local _pkg
  for _pkg in acme certbot certbot-dns-ovh; do
    (
      cd "$_repo/$_pkg"
      python -m build --wheel --no-isolation
    )
  done

  # man pages
  make -C "$_repo/acme/docs" man
  make -C "$_repo/certbot/docs" man
}

check() {
  # The three packages depend on each other but none of them is installed
  # while building the split package, so stage all wheels in a temporary
  # prefix and put it on PYTHONPATH.
  local _tmp="$srcdir/tmp_install"
  local _pkg
  rm -rf "$_tmp"
  for _pkg in acme certbot certbot-dns-ovh; do
    python -m installer --destdir="$_tmp" "$_repo/$_pkg"/dist/*.whl
  done
  local site_packages=$(python -c "import site; print(site.getsitepackages()[0])")
  export PYTHONPATH="$_tmp$site_packages"
  # upstream pytest.ini turns all warnings into errors:
  # - pytest-asyncio (when installed) emits a deprecation warning at startup
  # - python-cryptography >= 51 deprecates DSA, still referenced by acme/certbot
  export PYTEST_ADDOPTS="-p no:asyncio -W 'ignore:DSA is deprecated'"

  (
    cd "$_repo/acme"
    python -m pytest -v
  )

  (
    cd "$_repo/certbot"
    # https://github.com/certbot/certbot/issues/9606
    python \
      -m pytest \
      -W ignore::DeprecationWarning \
      --import-mode=importlib \
      src/certbot
  )

  (
    cd "$_repo/certbot-dns-ovh"
    # https://github.com/certbot/certbot/issues/9606
    python -m pytest -v -W ignore::DeprecationWarning
  )
}

package_python-acme-isolated() {
  pkgdesc='ACME protocol implementation in Python'
  url='https://github.com/certbot/certbot'
  depends=(
    python
    python-cryptography
    python-josepy
    python-pyopenssl
    python-pyrfc3339
    python-requests
  )
  provides=(python-acme)
  conflicts=(python-acme)

  cd "$_repo/acme"

  python -m installer --destdir="$pkgdir" dist/*.whl

  # man pages
  install -vDm644 -t "$pkgdir/usr/share/man/man1" docs/_build/man/*.1
}

package_certbot-isolated() {
  pkgdesc='An ACME client - version with isolated dns-lexicon to avoid conflict with python-lexicon'
  url='https://certbot.eff.org'
  depends=(
    ca-certificates
    python
    "python-acme-isolated=$pkgver-$pkgrel"
    python-configargparse
    python-configobj
    python-cryptography
    python-distro
    python-parsedatetime
    python-pyrfc3339
    dns-lexicon-isolated
  )
  optdepends=(
    'certbot-apache: Apache plugin for Let’s Encrypt client'
    'certbot-nginx: Nginx plugin for Let’s Encrypt client'
  )
  replaces=(letsencrypt)
  provides=(certbot)
  conflicts=(certbot)

  # systemd integration
  install -vDm644 -t "$pkgdir/usr/lib/systemd/system" certbot-renew.*
  install -vDm644 tmpfiles.conf "$pkgdir/usr/lib/tmpfiles.d/certbot.conf"

  cd "$_repo/certbot"

  python -m installer --destdir="$pkgdir" dist/*.whl

  # sometimes Python packaging tools don't set the correct permissions...
  chmod 755 "$pkgdir"/usr/bin/*

  # man pages
  install -vDm644 -t "$pkgdir/usr/share/man/man1" docs/_build/man/*.1
  install -vDm644 -t "$pkgdir/usr/share/man/man7" docs/_build/man/*.7
}

package_certbot-dns-ovh-isolated() {
  pkgdesc='OVH DNS Authenticator plugin for Certbot - version with isolated dns-lexicon to avoid conflict with python-lexicon'
  url='https://pypi.python.org/pypi/certbot-dns-ovh'
  depends=(
    "certbot-isolated=$pkgver-$pkgrel"
    "python-acme-isolated=$pkgver-$pkgrel"
  )
  provides=(certbot-dns-ovh)
  conflicts=(certbot-dns-ovh)

  cd "$_repo/certbot-dns-ovh"

  python -m installer --destdir="$pkgdir" dist/*.whl
}
