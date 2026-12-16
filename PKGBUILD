# Maintainer: spectroman <spectroman at spectronet dot org>
#
# resinview built from source: the public repository at the release tag,
# pinned by checksum. Updated by resinview's tag pipeline (aur:check sets
# pkgver and sha256sums with packaging/aur/update.sh, builds it in an
# Arch Linux container and tries it; then "aur" pushes it). For the prebuilt
# binary, see resinview-bin.

pkgname=resinview
pkgver=0.9.4
pkgrel=1
pkgdesc="Prepare and check resin (MSLA) prints: orient, support, hollow and slice STL to .pm7, analyse sliced files"
# cimgui-go ships its prebuilt Dear ImGui and GLFW for x86-64 Linux only.
arch=('x86_64')
url="https://resinview.spectronet.org"
license=('AGPL-3.0-only')
depends=('glibc' 'gcc-libs' 'libglvnd' 'libx11' 'libxcursor' 'libxrandr' 'libxinerama' 'libxi' 'hicolor-icon-theme')
makedepends=('git' 'go')
optdepends=('xdg-desktop-portal: the desktop'"'"'s own file dialogs (with its KDE or GTK backend)'
            'kdialog: file dialogs on KDE without the portal'
            'zenity: file dialogs elsewhere without the portal')
conflicts=('resinview-bin')
# cimgui-go links prebuilt static libraries; link-time optimisation of the
# Go side's C code against them buys nothing and can break the link.
options=('!lto')
source=("git+https://git.spectronet.org/public-access/resinview.git#tag=v${pkgver}")
sha256sums=('1bc212f94b4c67f7545bfaa0dba3725c3ddad3d4e68fbadddf1037a0a0847b87')

prepare() {
  cd resinview
  export GOPATH="${srcdir}/gopath"
  GOFLAGS=-modcacherw go mod download
}

build() {
  cd resinview
  export GOPATH="${srcdir}/gopath"
  export CGO_CPPFLAGS="${CPPFLAGS}"
  export CGO_CFLAGS="${CFLAGS}"
  export CGO_CXXFLAGS="${CXXFLAGS}"
  export CGO_LDFLAGS="${LDFLAGS}"
  export GOFLAGS="-buildmode=pie -trimpath -mod=readonly -modcacherw -buildvcs=false"
  go build -ldflags "-linkmode=external -X main.version=v${pkgver}" -o resinview ./cmd/resinview
}

check() {
  cd resinview
  export GOPATH="${srcdir}/gopath"
  export GOFLAGS="-trimpath -mod=readonly -modcacherw -buildvcs=false"
  CGO_ENABLED=0 go test ./internal/slice/... ./internal/format/... ./internal/analysis/... \
    ./internal/resin/... ./internal/mesh/... ./internal/project/...
}

package() {
  cd resinview
  install -Dm755 resinview -t "${pkgdir}/usr/bin/"
  install -Dm644 packaging/linux/resinview.desktop -t "${pkgdir}/usr/share/applications/"
  install -Dm644 packaging/linux/resinview-mime.xml "${pkgdir}/usr/share/mime/packages/resinview.xml"
  install -Dm644 packaging/linux/resinview.svg -t "${pkgdir}/usr/share/icons/hicolor/scalable/apps/"
  install -Dm644 packaging/linux/resinview.svg -t "${pkgdir}/usr/share/icons/hicolor/scalable/mimetypes/"
  install -Dm644 README.md -t "${pkgdir}/usr/share/doc/resinview/"
  install -Dm644 LICENSE internal/ui/fonts/*.txt -t "${pkgdir}/usr/share/licenses/resinview/"
}
