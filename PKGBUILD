# Maintainer: Cycatz <24320926+Cycatz@users.noreply.github.com>
pkgname=altype-git
_name=altype
pkgver=0.2.0.r0.g6f196c8
pkgrel=1
# The public history was squashed after r50, so versions restart at r1.
epoch=1
pkgdesc="Inline help for text you type or select, in any app, through your input method"
arch=(x86_64 aarch64)
url="https://github.com/Cycatz/altype"
license=(MIT)
depends=(fcitx5 json-c glibc libgcc libstdc++ python python-yaml python-regex
         python-openai python-icu4py python-wininfo)
makedepends=(git cmake wininfo python-build python-installer python-hatchling)
optdepends=('ibus-rime: experimental IBus support')
provides=(altype)
conflicts=(altype)
source=("git+$url.git")
sha256sums=(SKIP)

pkgver() {
  cd "$_name"
  if git describe --long --tags --abbrev=7 >/dev/null 2>&1; then
    git describe --long --tags --abbrev=7 | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
  else
    printf "0.2.0.r%s.g%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
  fi
}

build() {
  cd "$_name"
  python -m build --wheel --no-isolation
  cmake -S fcitx5-altype -B fcitx5-altype/build -DCMAKE_BUILD_TYPE=None -DCMAKE_INSTALL_PREFIX=/usr
  cmake --build fcitx5-altype/build
}

package() {
  cd "$_name"
  python -m installer --destdir="$pkgdir" dist/*.whl
  DESTDIR="$pkgdir" cmake --install fcitx5-altype/build
  # The user service, running the packaged altype.
  sed 's|%h/.local/bin/altype|/usr/bin/altype|' systemd/altype.service |
    install -Dm644 /dev/stdin "$pkgdir/usr/lib/systemd/user/altype.service"
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname"
}
