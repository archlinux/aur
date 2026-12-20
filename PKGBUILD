# Maintainer: spectroman <spectroman at spectronet dot org>
#
# rpicard built from source: the public repository at the release tag,
# pinned by checksum. Updated by RPicard's tag pipeline (aur:check sets
# pkgver and sha256sums with packaging/aur/update.sh, builds it in an
# Arch Linux container and tries it; then "aur" pushes it). For the prebuilt
# binary, see rpicard-bin.

pkgname=rpicard
pkgver=0.7.0
pkgrel=1
pkgdesc="Raspberry Pi SD card manager: back up, write, test, check and boot Pi SD cards in a virtual Pi"
arch=('x86_64' 'aarch64')
url="https://rpicard.spectronet.org"
license=('AGPL-3.0-only' 'OFL-1.1')
depends=('glibc' 'libglvnd' 'libx11' 'libxcursor' 'libxrandr' 'libxinerama' 'libxi' 'libxxf86vm'
         'libxkbcommon' 'wayland' 'hicolor-icon-theme'
         'util-linux' 'polkit' 'acl' 'e2fsprogs' 'dosfstools' 'udisks2')
makedepends=('git' 'go')
optdepends=('qemu-img: boot cards and images in a virtual Pi'
            'qemu-system-aarch64: virtual Pi 3, 4 and 5'
            'qemu-system-arm: virtual Pi Zero, 1 and 2'
            'xz: faster decompression when writing an OS'
            'bzip2: faster decompression when writing an OS'
            'fakeroot: write Arch Linux ARM with e2fsprogs older than 1.47.1')
conflicts=('rpicard-bin')
source=("git+https://git.spectronet.org/public-access/rpicard.git#tag=v${pkgver}")
sha256sums=('2e5a2631494a8eb777c133aade6ac4199ac337089fbef297467e6c7aeb654e9d')

prepare() {
  cd rpicard
  export GOPATH="${srcdir}/gopath"
  GOFLAGS=-modcacherw go mod download
}

build() {
  cd rpicard
  export GOPATH="${srcdir}/gopath"
  export CGO_CPPFLAGS="${CPPFLAGS}"
  export CGO_CFLAGS="${CFLAGS}"
  export CGO_CXXFLAGS="${CXXFLAGS}"
  export CGO_LDFLAGS="${LDFLAGS}"
  export GOFLAGS="-buildmode=pie -trimpath -mod=readonly -modcacherw -buildvcs=false"
  go build -ldflags "-linkmode=external -X main.version=v${pkgver}" -o rpicard ./cmd/rpicard
  for s in 16 22 32 48 64 128 256 512; do
    ./rpicard --write-icon "rpicard-$s.png" "$s"
  done
}

check() {
  cd rpicard
  export GOPATH="${srcdir}/gopath"
  export GOFLAGS="-trimpath -mod=readonly -modcacherw -buildvcs=false"
  # The packages without the GUI (no cgo); tests needing a real card or
  # root skip themselves.
  CGO_ENABLED=0 go test ./internal/fatfs/... ./internal/vm/... ./internal/firstboot/... ./internal/deps/...
}

package() {
  cd rpicard
  install -Dm755 rpicard -t "${pkgdir}/usr/bin/"
  for s in 16 22 32 48 64 128 256 512; do
    install -Dm644 "rpicard-$s.png" "${pkgdir}/usr/share/icons/hicolor/${s}x${s}/apps/rpicard.png"
  done
  install -Dm644 packaging/org.spectronet.rpicard.desktop -t "${pkgdir}/usr/share/applications/"
  install -Dm644 README.md -t "${pkgdir}/usr/share/doc/rpicard/"
  install -Dm644 LICENSE assets/VT323-OFL.txt -t "${pkgdir}/usr/share/licenses/rpicard/"
}
