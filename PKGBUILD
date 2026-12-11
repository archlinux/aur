# Maintainer: Matthew Sexton <Matthew@asylumtech.com>

pkgname=tui-tools-suite
pkgver=0.1.0
pkgrel=1
pkgdesc="Suite of single-binary Linux sysadmin TUIs that preview every command before executing"
arch=('x86_64')
url="https://github.com/tui-tools"
license=('MIT')
depends=('glibc' 'bash')
makedepends=('go>=1.27')
optdepends=(
  'ufw: firewall backend for tui-firewall'
  'firewalld: firewall backend for tui-firewall'
  'nftables: firewall backend for tui-firewall'
  'snapper: btrfs snapshot management for tui-snapper'
  'smartmontools: SMART drive health for tui-disk'
  'fzf: interactive tool picker for tui -i'
  'docker: container management for tui-containers'
  'podman: container management for tui-containers'
  'tailscale: node management for tui-tailscale'
)

_tools=(
  "tui-cert=0.1.0"
  "tui-containers=0.1.0"
  "tui-cron=0.1.0"
  "tui-disk=0.1.0"
  "tui-firewall=1.0.1"
  "tui-logs=0.1.0"
  "tui-network=0.1.0"
  "tui-secure=0.1.0"
  "tui-snapper=0.1.0"
  "tui-ssh=0.1.0"
  "tui-systemd=0.1.0"
  "tui-tailscale=0.1.0"
  "tui-update=0.1.0"
  "tui-users=0.1.0"
)

provides=()
conflicts=()
source=()
for _entry in "${_tools[@]}"; do
  _name="${_entry%%=*}"
  _ver="${_entry#*=}"
  provides+=("$_name")
  conflicts+=("$_name" "$_name-bin" "$_name-git")
  source+=("${_name}-${_ver}.tar.gz::https://github.com/tui-tools/${_name}/archive/refs/tags/v${_ver}.tar.gz")
done
source+=('tui')
sha256sums=('79f41ba845510b229d15a0f7fbe3a32a45b619abec6fb29e117a51ed987a03be'
            '4fee7f99bba93d4585db88f4ab6b908266ab9c4e78265467891b4eef966d67d0'
            'c0290fababffba6d1615c02b909b79b0572b42989c70b8b8b5443bfb0fe4be95'
            '3be74116efffbabdd1fa589ffc29b116e58e02bd509980920bec89c648f9caad'
            'ec2e59d427300a34bfaae13039746a8a562ce6e41dff0033b6b90b9864ec0009'
            '93b0561fd986da92a064c4d87e911ff26cad461c12570ae1cf03c5549bd13730'
            'f02cc5c350ad76826aa14831513e9a9d0fa62506c501fa00aefb9bdc0b9a911f'
            '8a6d3dbfb87d4d6323d353f5966cf390ea0457eddc8ecd4f341825a0353dc93b'
            '0a83efc7c4fd24914f8277029f917862c86d95731bbc2d6dacda511799ea382a'
            '2ee409c60f8f1bdc3416aeaa6e783c21785e6df1ba6f6e58e8af19570babf880'
            'f20b654786a9c72f658b40244c5504913d8f8f74285ef7c37e8ffba9e8984ed8'
            '4143ea43094c1e387df80f1f400cd44f74bf9ab08e4c7b9fb02a7afc264aeec6'
            '64ac65ad78d098cc2366e345f3b6cbe395f487fb79bb947348204fdb4b326154'
            '83afff957d84fb4fc77b1648954c3ba9ee1893eae968699c4f9317651005fccb'
            '4a18844f5648fe5e32cc6d6d5a440ef693ac4f9f382863b37d9460d9ca2d24d7')

prepare() {
  export GOPATH="$srcdir/gopath"
  for _entry in "${_tools[@]}"; do
    _name="${_entry%%=*}"
    _ver="${_entry#*=}"
    (
      cd "$srcdir/${_name}-${_ver}"
      go mod download -modcacherw
    )
  done
}

build() {
  export GOPATH="$srcdir/gopath"
  export CGO_CPPFLAGS="${CPPFLAGS}"
  export CGO_CFLAGS="${CFLAGS}"
  export CGO_CXXFLAGS="${CXXFLAGS}"
  export CGO_LDFLAGS="${LDFLAGS}"
  export GOFLAGS="-buildmode=pie -trimpath -ldflags=-linkmode=external -mod=readonly -modcacherw"

  mkdir -p "$srcdir/build"
  for _entry in "${_tools[@]}"; do
    _name="${_entry%%=*}"
    _ver="${_entry#*=}"
    (
      cd "$srcdir/${_name}-${_ver}"
      if [[ -d "./cmd/${_name}" ]]; then
        go build -o "$srcdir/build/${_name}" "./cmd/${_name}"
      else
        go build -o "$srcdir/build/${_name}" .
      fi
    )
  done
}

package() {
  for _entry in "${_tools[@]}"; do
    _name="${_entry%%=*}"
    install -Dm755 "$srcdir/build/${_name}" "$pkgdir/usr/bin/${_name}"
  done

  # Wrapper script
  install -Dm755 "$srcdir/tui" "$pkgdir/usr/bin/tui"

  # All repos are MIT; install license once from the first tool
  _first="${_tools[0]}"
  install -Dm644 "$srcdir/${_first%%=*}-${_first#*=}/LICENSE" \
    "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
