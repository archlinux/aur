# Maintainer: lucas007 <lucaszhou007@163.com>
#
# SearXNG from upstream master, pinned to a commit for reproducible builds.
# lilac tracks master HEAD via the GitHub commits API and moves _commit
# forward (see lilac.yaml); that _commit diff line is what satisfies the AUR
# gate for -git packages (pkgver/pkgrel-only diffs never pass).
#
# Dependencies follow Arch's model: every Python requirement is a system
# package (no pip, no venv). Where Arch offers a virtual provider name, the
# virtual name is used:
#   redis         -> provided by valkey (cache server)
#   python-pyyaml -> provided by python-yaml
# The `valkey` Python client is AUR-only; use the existing AUR package
# python-valkey-git (it provides the virtual name python-valkey). A local
# shadow with the same name is built by lilac for the clean chroot.
pkgname=searxng-git-autotrack
_pkgname=searxng
_commit='3d7dbb6a3d56a70ee3126750a152168a9baca078'
pkgver=r9957.3d7dbb6
pkgrel=1
pkgdesc='Privacy-respecting, hackable metasearch engine (master, lilac-tracked)'
arch=('any')
url='https://searxng.org/'
license=('AGPL-3.0-or-later')
depends=(
  'python>=3.10'
  'python-certifi'
  'python-babel'
  'python-flask-babel'
  'python-flask'
  'python-jinja'
  'python-lxml'
  'python-pygments'
  'python-dateutil'
  'python-pyyaml'
  'python-curl_cffi'
  'python-valkey-git'
  'python-markdown-it-py'
  'python-msgspec'
  'python-typer'
  'python-isodate'
  'python-whitenoise'
  'python-typing_extensions'
  'redis'
)
makedepends=('git' 'python-build' 'python-installer' 'python-setuptools' 'python-wheel' 'python-yaml')
provides=('searxng')
conflicts=('searx' 'searx-git' 'searxng' 'searxng-git' 'searxng-uwsgi' 'searxng-uwsgi-git' 'searxng-uwsgi-novenv-git' 'searxng-rama')
backup=('etc/searxng/settings.yml' 'etc/searxng/limiter.toml' 'etc/searxng/searxng.env')
source=(
  "${_pkgname}::git+https://github.com/searxng/searxng.git#commit=${_commit}"
  'settings.yml'
  'searxng.env'
  'searxng.service'
  'searxng.sysusers'
  'searxng.tmpfiles'
)
sha512sums=('SKIP'
            'c32e3136051782b8843435bc230ef89e940e23ebba801df8048c3542b522f9ded97907a2aa54ca48be3d19b1cfce192dadd61520e2405c340b14dfb1aa695bc4'
            '8d631ea939b14f40daf03a7bf2343364012185e75421c623a41b5d404045c1d2a653132897fc24656ab3d3e629169935fd06b22e9608b110dc3be9f1f5e00433'
            '69a9d09c8d6b58426efb81185039aba984bc0fd405a16460019a2d07ae68c17d38fa74a1f48b052e0cbbd1ea1f0830ae87dd3a5ecc724c73c58e68f730c1dd14'
            '0334102bd1009811477e70991dc1721311d356c4b3d70124387dd128685b357da7ff188478c690730d2111536186b6ff52a7c08a7dd6f32989f2919901bcb0b6'
            '65cdcbed41457491c66f8469b68e53e4e7d7bf45357da78f2388a8cfcc4d42172fbd9cc1edc082861589f2ee42c1f7f18d1ab3db612e4dad6d4a6a0ae94b2501')

pkgver() {
  cd "$srcdir/$_pkgname"
  printf 'r%s.%s' "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

build() {
  cd "$srcdir/$_pkgname"

  # Freeze the version reported by SearXNG so it matches the pinned commit
  # and no .git directory is needed at runtime.
  export SEARXNG_SETTINGS_PATH="$srcdir/settings.yml"
  python -m searx.version freeze
  sed -i "s|^GIT_URL =.*|GIT_URL = 'https://github.com/searxng/searxng'|" searx/version_frozen.py
  sed -i "s|^GIT_BRANCH =.*|GIT_BRANCH = 'master'|" searx/version_frozen.py

  python -m build --wheel --no-isolation
}

package() {
  cd "$srcdir/$_pkgname"
  python -m installer --destdir="$pkgdir" dist/*.whl

  install -Dm640 "$srcdir/settings.yml" "$pkgdir/etc/searxng/settings.yml"
  install -Dm640 "$srcdir/searxng.env" "$pkgdir/etc/searxng/searxng.env"
  install -Dm640 searx/limiter.toml "$pkgdir/etc/searxng/limiter.toml"
  install -Dm644 "$srcdir/searxng.service" "$pkgdir/usr/lib/systemd/system/searxng.service"
  install -Dm644 "$srcdir/searxng.sysusers" "$pkgdir/usr/lib/sysusers.d/searxng.conf"
  install -Dm644 "$srcdir/searxng.tmpfiles" "$pkgdir/usr/lib/tmpfiles.d/searxng.conf"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.rst "$pkgdir/usr/share/doc/$pkgname/README.rst"
}
