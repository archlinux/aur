# Maintainer: SteamedFish <steamedfish@hotmail.com>

pkgname=rke2
pkgver=1.37.4+rke2r1
pkgrel=1
pkgdesc='Rancher Kubernetes Engine v2 - next-generation Kubernetes distribution (built from source)'
arch=('x86_64')
url='https://github.com/rancher/rke2'
license=('Apache-2.0')
depends=('ca-certificates' 'conntrack-tools' 'socat' 'ipset' 'ethtool')
makedepends=('go' 'gcc' 'git')
options=('!lto' '!debug')
source=("$pkgname-$pkgver.tar.gz::https://github.com/rancher/rke2/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('6ada30ffaa7e8c81495e7480aa1f9cbe79673e8eae1b60ebd86bf3ee2da41d38')

_sourcename="rke2-${pkgver//+/-}"

prepare() {
  cd "$srcdir/$_sourcename"
  # scripts/version.sh runs `git rev-parse HEAD` unconditionally, but the GitHub
  # tag tarball has no .git directory. Provide a local snapshot commit for it.
  if [ ! -d .git ]; then
    git init -q
    git -c user.name='Arch Packager' -c user.email='packager@archlinux.org' add -A
    git -c user.name='Arch Packager' -c user.email='packager@archlinux.org' commit -qm "source snapshot v$pkgver"
  fi
  export GOPATH="$srcdir/gopath"
  export GOCACHE="$srcdir/gocache"
  export GOPROXY="${GOPROXY:-https://proxy.golang.org,direct}"
  go mod download
}

build() {
  cd "$srcdir/$_sourcename"
  export GOPATH="$srcdir/gopath"
  export GOCACHE="$srcdir/gocache"
  export GOAMD64=v1
  # Ensures version.sh embeds VERSION=v$pkgver and runtime image tag v<...>-rke2r1.
  export GITHUB_ACTION_TAG="v$pkgver"
  export GOFLAGS="${GOFLAGS:-} -trimpath -modcacherw"
  ./scripts/build-binary
}

check() {
  cd "$srcdir/$_sourcename"
  ./bin/rke2 --version
}

package() {
  cd "$srcdir/$_sourcename"
  install -Dm755 bin/rke2 "$pkgdir/usr/bin/rke2"
  install -Dm755 bundle/bin/rke2-killall.sh "$pkgdir/usr/bin/rke2-killall.sh"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 bundle/share/rke2/rke2-cis-sysctl.conf "$pkgdir/usr/share/rke2/rke2-cis-sysctl.conf"
  install -dm755 "$pkgdir/etc/rancher/rke2"

  local s
  for s in server agent; do
    sed -e 's|/usr/local/bin/rke2|/usr/bin/rke2|g' \
        -e 's|EnvironmentFile=-/usr/local/lib/systemd/system/%N.env|EnvironmentFile=-/usr/lib/systemd/system/%N.env|' \
        -e 's|/sbin/modprobe|/usr/bin/modprobe|g' \
        "bundle/lib/systemd/system/rke2-$s.service" \
        > "$srcdir/rke2-$s.service"
    install -Dm644 "$srcdir/rke2-$s.service" "$pkgdir/usr/lib/systemd/system/rke2-$s.service"
    install -Dm644 "bundle/lib/systemd/system/rke2-$s.env" "$pkgdir/usr/lib/systemd/system/rke2-$s.env"
  done
}
