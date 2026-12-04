# Maintainer: lucas007 <lucaszhou007@163.com>
#
# Git variant of python-modelscope-hub, tracking the upstream main branch.
# Upstream cuts release tags on separate branches (v0.7.1+ are not reachable
# from main), so pkgver() takes the version declared in src/modelscope_hub/
# version.py instead of `git describe`, which would anchor on v0.7.0 and
# understate the version. _commit is pinned for reproducibility and moved
# forward by lilac (update_on: GitHub commits API); its diff line also
# satisfies the -git AUR gate (pkgver/pkgrel-only diffs never pass it).

_commit='2e450ae41c67e940f1d7bf35a9ae3e3113ee0bcb'
pkgname=python-modelscope-hub-git
_name=modelscope_hub
pkgver=0.7.2.r245.g2e450ae
pkgrel=3
pkgdesc='The official Python client to connect with ModelScope Hub (git version)'
arch=('any')
url='https://github.com/modelscope/modelscope_hub'
license=('Apache-2.0')
# Versioned provide: python-modelscope depends on modelscope-hub>=0.7.0 and
# the injected -git artifact must satisfy that floor inside the chroot. The
# number mirrors src/modelscope_hub/version.py (pre_build keeps it in sync).
provides=('python-modelscope-hub=0.7.2')
conflicts=('python-modelscope-hub')
depends=(
  'python'
  'python-cryptography'
  'python-filelock'
  'python-requests>=2.28'
  'python-tqdm>=4.64.0'
  'python-urllib3>=1.26'
)
makedepends=('git' 'python-build' 'python-installer' 'python-setuptools' 'python-wheel')
source=("$_name::git+https://github.com/modelscope/modelscope_hub.git#commit=$_commit")
b2sums=('SKIP')

pkgver() {
  cd "$_name"
  local _ver
  # version.py declares the dev version ("0.7.2+main" on main); keep the
  # declared version and append the total commit count + short sha.
  _ver=$(sed -n 's/^__version__ *= *"\([^"]*\)".*$/\1/p' src/modelscope_hub/version.py | sed 's/+main$//')
  printf '%s.r%s.g%s' "${_ver:-0}" "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

build() {
  cd "$_name"
  python -m build --wheel --no-isolation
}

package() {
  cd "$_name"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
