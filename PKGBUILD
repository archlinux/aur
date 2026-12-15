# Maintainer: Radu Macocian <radu@macocian.com>
# "oasis" on the AUR is an unrelated program, which also installs /usr/bin/oasis.
pkgname=oasis-player
_reponame=oasis
pkgver=0.1.0
pkgrel=1
pkgdesc="Desktop music player for Navidrome servers, with gapless playback, smart playlists and a zoomable artist cloud."
arch=('x86_64')
url="https://git.macocian.com/radumaco/oasis"
license=('GPL-3.0-or-later' 'OFL-1.1')
depends=('glibc' 'mpv' 'libglvnd' 'libx11' 'libxcb' 'libxcursor' 'libxfixes'
  'libxkbcommon' 'libxkbcommon-x11' 'wayland')
makedepends=('go' 'vulkan-headers')
optdepends=('org.freedesktop.secrets: save the password between sessions'
  'vulkan-driver: render with Vulkan when OpenGL ES is unavailable')
conflicts=('oasis')
source=("$pkgname-$pkgver.tar.gz::$url/archive/v$pkgver.tar.gz")
sha256sums=('fbc40392c9ab9512e98ebb146b0d6df1a0d087bfa520d8144de9db1165abbea9')

prepare() {
  cd "$srcdir/$_reponame"
  export GOPATH="$srcdir/gopath"
  go mod download -modcacherw
}

build() {
  cd "$srcdir/$_reponame"
  export GOPATH="$srcdir/gopath"
  export CGO_ENABLED=1
  export CGO_CPPFLAGS="$CPPFLAGS"
  export CGO_CFLAGS="$CFLAGS"
  export CGO_CXXFLAGS="$CXXFLAGS"
  export CGO_LDFLAGS="$LDFLAGS"
  # The archive has no git metadata, so the version is passed in. buildvcs is
  # off because Go would otherwise record the revision of the AUR checkout.
  go build -trimpath -buildmode=pie -mod=readonly -modcacherw -buildvcs=false \
    -ldflags "-linkmode=external -X oasis/internal/buildinfo.Version=v$pkgver" \
    -o build/ ./cmd/oasis ./cmd/oasisctl
}

package() {
  cd "$srcdir/$_reponame"

  install -Dm755 build/oasis "$pkgdir/usr/bin/oasis"
  install -Dm755 build/oasisctl "$pkgdir/usr/bin/oasisctl"

  install -Dm644 packaging/oasis.desktop "$pkgdir/usr/share/applications/oasis.desktop"
  install -Dm644 packaging/oasis.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/oasis.svg"

  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -m644 internal/ui/theme/fonts/*-LICENSE.txt "$pkgdir/usr/share/licenses/$pkgname/"
}
