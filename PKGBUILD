# Maintainer: Yakov Till <yakov.till@gmail.com>

pkgname=huntdeck
pkgver=1.10.0
pkgrel=1
pkgdesc="Self-hosted bug bounty scope tracker (HackerOne, Bugcrowd, Intigriti, YesWeHack)"
arch=('x86_64' 'aarch64')
url="https://huntdeck.io"
license=('FSL-1.1-ALv2')
# Every platform is reached over TLS, and so is the starter seed: base does not
# ship a trust store, so without this every request fails with "certificate
# signed by unknown authority" and the app just starts empty.
depends=('ca-certificates')
makedepends=('go')
optdepends=(
  'chromium: website logins (HackerOne, Intigriti, Bugcrowd, YesWeHack) and pending invitations'
  'xorg-server-xvfb: virtual display for the login browser when no X display is available'
  'x11vnc: VNC server behind HUNTDECK_VNC'
  'novnc: browser VNC client at /novnc/ behind HUNTDECK_VNC'
)
backup=('etc/huntdeck/huntdeck.env')
source=("${pkgname}-${pkgver}.tar.gz::https://github.com/mdpsec/huntdeck/archive/refs/tags/v${pkgver}.tar.gz"
        "${pkgname}.service"
        "${pkgname}.sysusers"
        "${pkgname}.env")
sha256sums=('9e18c9a9ebe82d44a7411a77d51beea2f27d5dba168e1d69febcf8036f24d3e3'
            'd014c72e3de1d2f16d0542a7cbaa64378a8c8263635d3d69aa9d701a25df5d34'
            '08f619cd9ea99e9d0953e8be118ff42697345a489f1f923179f5e8edce8b85c9'
            '97d75a81f44618aeed59c6e760e5f65fc8d46f820c50a852ed143c7d87f5c609')

latestver() {
  gh api --paginate repos/mdpsec/huntdeck/tags --jq '.[].name' |
    sed -nE 's/^v([0-9]+(\.[0-9]+)*)$/\1/p' | sort -V | tail -1
}

build() {
  cd "${pkgname}-${pkgver}"
  export CGO_ENABLED=0
  # -buildvcs=false: the build tree sits inside this package's git repo, and go
  # would otherwise stamp that repo's HEAD (and "-dirty") into the binary as the
  # version's revision, which is not the source it was built from.
  # No -s -w: makepkg's strip option applies to whatever the builder's
  # makepkg.conf says, so a builder that keeps debug symbols gets a usable
  # -debug package instead of an empty one.
  GOFLAGS='-buildmode=pie -trimpath -buildvcs=false -mod=readonly -modcacherw' \
    go build -ldflags "-X github.com/mdpsec/huntdeck/internal/version.Version=v${pkgver}" \
    -o "${pkgname}" ./cmd/huntdeck
}

check() {
  cd "${pkgname}-${pkgver}"
  export CGO_ENABLED=0
  # -race needs cgo, and upstream has no hosted CI, so this is the only thing
  # that runs its suite. Tests that need a real Chrome, an Xvfb or a platform
  # account (HUNTDECK_LIVE_TESTS=1) skip themselves.
  GOFLAGS='-modcacherw' go test -count=1 ./...
}

package() {
  cd "${pkgname}-${pkgver}"
  install -Dm755 "${pkgname}" "${pkgdir}/usr/bin/${pkgname}"

  install -Dm644 "${srcdir}/${pkgname}.service" "${pkgdir}/usr/lib/systemd/system/${pkgname}.service"
  install -Dm644 "${srcdir}/${pkgname}.sysusers" "${pkgdir}/usr/lib/sysusers.d/${pkgname}.conf"
  # credentials live here: root-only, and pacman keeps that mode on upgrade
  install -Dm600 "${srcdir}/${pkgname}.env" "${pkgdir}/etc/huntdeck/${pkgname}.env"

  # FSL-1.1-ALv2 is not in /usr/share/licenses/common, so the text ships here.
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
