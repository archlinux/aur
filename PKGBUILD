# Maintainer: Alexandre Bury <alexandre.bury@gmail.com>
#
# The Docker worker, packaged separately from aurcache-worker because it needs
# none of what that package needs: it delegates each build to a container over
# the Docker socket, so there is no devtools, no chroot, no patched
# makechrootpkg and no sudo. The hybrid image installs this package too,
# rather than copying a loose binary in.
#
# It ships the build agent, the statically linked program that it copies into
# each build's container. _aurcache_cargo_build (packaging/common.sh) builds
# the agent for this package.

pkgname=aurcache-worker-docker
pkgver=0.6.0
pkgrel=4
pkgdesc="Docker build worker for AURCache"
arch=(x86_64 aarch64 armv7h)
url="https://github.com/Lukas-Heiligenbrunner/AURCache"
license=(MIT)
# It speaks to the Docker socket directly through bollard, so it needs neither
# the docker CLI nor a local daemon -- the socket may well be the host's.
depends=(gcc-libs)
optdepends=('docker: to run builds against a local daemon'
            'podman: likewise, via its Docker-compatible socket'
            'openssh: to give builds the SSH key in WORKER_GIT_SSH_KEY')
makedepends=(cargo git)
# See the aurcache-worker PKGBUILD: !lto is load-bearing for the vendored C in
# aws-lc-sys and ring, and !strip because cargo does the stripping.
options=(!strip !lto !debug)
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('a9acb44acf00bfbb98dabec4d99355e7af6e4851c1b5cfbd9cecc0b890e8bd8c')

_srcdir="AURCache-$pkgver"

prepare() {
    cd "$_srcdir/backend"
    export RUSTUP_TOOLCHAIN=stable
    cargo fetch --locked
}

build() {
    source "$srcdir/$_srcdir/packaging/common.sh"
    cd "$_srcdir/backend"
    _aurcache_cargo_build -p aurcache-worker-docker
}

package() {
    source "$srcdir/$_srcdir/packaging/common.sh"
    cd "$_srcdir"
    packaging/install-files.sh worker-docker "$pkgdir" "$PWD" "backend/$(_aurcache_release_dir)"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
