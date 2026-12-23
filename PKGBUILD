# Maintainer: Petrov Vlad <petrov.vlad@ya.ru>

pkgname=fb2cng
pkgver=2.2.1
pkgrel=1
pkgdesc="Unified converter of FB2 files to EPUB2/3, KEPUB, AZW3, AZW8/KFX, PDF, TXT/MD"
arch=('x86_64' 'aarch64' 'i686')
url="https://github.com/rupor-github/fb2cng"
license=('GPL-3.0-only')
depends=()
makedepends=('go' 'git' 'curl' 'unzip' 'wget')
provides=('fbc')
conflicts=('fb2converter-bin')
options=('!lto')

source=("git+https://github.com/rupor-github/fb2cng.git#tag=v${pkgver}")
sha256sums=('875a0b13f4d266ea1654dadbca1ff26c774bef389ca0f9b4b8520572128eaea6')

prepare() {
 cd "$pkgname"
 sed -i '/- task: pre-commit-install/d' Taskfile.yaml
}

build() {
  cd "$pkgname"

 # case "$CARCH" in
 #   x86_64)  _goarch=amd64 ;;
 #   aarch64) _goarch=arm64 ;;
 #   i686)    _goarch=386   ;;
 #   *)       error "unsupported architecture: $CARCH"; return 1 ;;
 # esac
 # 
 # sed -i "s/GOARCH: 'amd64'/GOARCH: '${_goarch}'/" Taskfile.yaml
  export GITHUB_REF="refs/tags/v${pkgver}"

  export CGO_CPPFLAGS="${CPPFLAGS}"
  export CGO_CFLAGS="${CFLAGS}"
  export CGO_CXXFLAGS="${CXXFLAGS}"
  export CGO_LDFLAGS="${LDFLAGS}"
  export GOFLAGS="-buildmode=pie -trimpath -mod=readonly -modcacherw"
  go tool task
}

package() {
  cd "$pkgname"
  install -Dm755 build/fbc "$pkgdir/usr/bin/fbc"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
