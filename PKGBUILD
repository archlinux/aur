# Maintainer: Celti B. <celti@celti.name>
# Contributor: devins.page <devin@devins.page>

pkgname=restray
pkgver=0.36.0
pkgrel=1
pkgdesc='powerful but friendly backup program that runs in your tray, powered by restic'
arch=('x86_64')
url='https://devins.page/restray'
license=('GPL-3.0-only')
depends=('glibc' 'hicolor-icon-theme' 'restic')
makedepends=('go')
optdepends=('zenity: dialogs and download progress'
            'rustic: alternative backend to restic'
            'rclone: rclone repositories')
source=("$pkgname-v$pkgver.tar.gz::https://tangled.org/devins.page/$pkgname/archive/refs/tags/v$pkgver.tar.gz")
b2sums=('8fb70044657f96913d68952f077eb2e60fc61475d4356dcfd8fbfb431752d9cd6c351bce3f8ac15d407bfebe0dfd36017af991f26d44219f3a2787879ae73a8f')

prepare() {
  cd "${pkgname}-v${pkgver}"
  export GOPATH="${srcdir}"
  go mod download -modcacherw
}

build() {
  cd "$pkgname-v$pkgver"
  export CGO_CPPFLAGS="${CPPFLAGS}"
  export CGO_CFLAGS="${CFLAGS}"
  export CGO_CXXFLAGS="${CXXFLAGS}"
  export CGO_LDFLAGS="${LDFLAGS}"
  export GOPATH="${srcdir}"
  export GOFLAGS="-buildmode=pie -trimpath -ldflags=-linkmode=external -mod=readonly -modcacherw"
  go build -o build/ ./cmd/...
}

check() {
  cd "$pkgname-v$pkgver"
  go test ./...
}

package() {
  cd "$pkgname-v$pkgver"
  install -Dm755 build/$pkgname "$pkgdir"/usr/bin/$pkgname
  install -Dm644 packaging/linux/$pkgname-user.service "$pkgdir"/usr/lib/systemd/user/$pkgname.service
  install -Dm644 -t "$pkgdir"/usr/lib/systemd/system/ packaging/linux/$pkgname.service
  install -Dm644 -t "$pkgdir"/usr/share/applications/ packaging/linux/$pkgname.desktop
  install -Dm644 cmd/restray/icons/icon.svg "$pkgdir"/usr/share/icons/hicolor/scalable/apps/$pkgname.svg
}
