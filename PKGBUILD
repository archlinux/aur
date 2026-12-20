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
# The `valkey` Python client is AUR-only; the local shadow package
# `python-valkey` installs it as an Arch package and the AUR variant
# python-valkey-git provides the same virtual name for end users.
pkgname=searxng-git-autotrack
_pkgname=searxng
_commit=d32e8c0b9d3457cb8fac222ab7696fe0dd1a7504
pkgver=r9953.d32e8c0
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
  'python-valkey'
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
backup=('etc/searxng/settings.yml' 'etc/searxng/limiter.toml')
source=(
  "${_pkgname}::git+https://github.com/searxng/searxng.git#commit=${_commit}"
  'settings.yml'
  'searxng.service'
  'searxng.sysusers'
  'searxng.tmpfiles'
)
sha512sums=('SKIP'
            'af84fb0f1c1cc2515837cd21f93c1fe82486b3d9e561bb124997ee7d23bf04eceb4850eb5bf41e3f532bac3518ca125426d871356ebf32288f709706ef0cfba7'
            '1ff84ecf13fff4d143d72ca8d96ad7f35aeb6fc6236fcfe140cc1c99c1fab88cf42bd91bd674c204498970ec89ff59b79f27d3da5dd04e6a4f6bdabfa19eedec'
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
  install -Dm640 searx/limiter.toml "$pkgdir/etc/searxng/limiter.toml"
  install -Dm644 "$srcdir/searxng.service" "$pkgdir/usr/lib/systemd/system/searxng.service"
  install -Dm644 "$srcdir/searxng.sysusers" "$pkgdir/usr/lib/sysusers.d/searxng.conf"
  install -Dm644 "$srcdir/searxng.tmpfiles" "$pkgdir/usr/lib/tmpfiles.d/searxng.conf"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.rst "$pkgdir/usr/share/doc/$pkgname/README.rst"
}
