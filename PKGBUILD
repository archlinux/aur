# Maintainer: Shalygin Konstantin <k0ste@k0ste.ru>
# Contributor: Shalygin Konstantin <k0ste@k0ste.ru>

pkgname='openvpn-auth-oauth2'
pkgver='2.4.2'
pkgrel='1'
pkgdesc='A Plugin/management interface client for OpenVPN server to handle an OIDC based single sign-on (SSO) auth flows'
arch=('x86_64' 'x86_64_v3' 'aarch64')
_uri="github.com/jkroepke"
url="https://${_uri}/${pkgname}"
license=('MIT')
makedepends=('go' 'git')
depends=('openvpn>=2.6.2')
source=("${pkgname}-${pkgver}.tar.gz::https://codeload.${_uri}/${pkgname}/tar.gz/refs/tags/v${pkgver}")
sha256sums=('dae95cffb5bb08503b27c66304b83e7f0df24ff1d0d91f38e3853bdf5ade2f84')
backup=("etc/conf.d/${pkgname}"
	"etc/${pkgname}/config.yaml")

prepare() {
  export GOPATH="${srcdir}/gopath"
  export GOBIN="${GOPATH}/bin"
  export GOTMPDIR="${GOPATH}/tmp"
  export GOCACHE="${srcdir}/cache/go-cache"
  export GOMODCACHE="${srcdir}/cache/go"
  mkdir -p "${GOPATH}/src/${_uri}"
  mkdir -p "${GOTMPDIR}"
  eval "$(go env | grep -e "GOHOSTOS" -e "GOHOSTARCH")"
  ln -snf "${srcdir}/${pkgname}-${pkgver}" "${GOPATH}/src/${_uri}/${pkgname}"

  sed --in-place \
    --expression 's|/etc/sysconfig|/etc/conf.d|g' \
    --expression 's|CapabilityBoundingSet=|CapabilityBoundingSet=CAP_NET_BIND_SERVICE|g' \
    --expression 's|AmbientCapabilities=|AmbientCapabilities=CAP_NET_BIND_SERVICE|g' \
    --expression '/PrivateUsers=true/d' \
  "${pkgname}-${pkgver}/packaging/usr/lib/systemd/system/${pkgname}.service"
}

build() {
  cd "${GOPATH}/src/${_uri}/${pkgname}"
  export CGO_CFLAGS="${CFLAGS} ${DEBUG_CFLAGS}"
  export CGO_LDFLAGS="${LDFLAGS}"
  export CGO_CPPFLAGS="${CPPFLAGS}"
  export CGO_CXXFLAGS="${CXXFLAGS} ${DEBUG_CXXFLAGS}"

  for e in "cmd" "lib"
    do

      if [[ "${e}" == "lib" ]]
        then
          mode="c-shared"
          outname="${pkgname}.so"
      else
          mode="pie"
          outname="${pkgname}"
      fi

      GOOS="${GOHOSTOS}" GOARCH="${GOHOSTARCH}" \
      BUILDTAGS="no_otel" go build \
        -buildmode="${mode}" \
        -trimpath \
        -mod="readonly" \
        -modcacherw \
        -ldflags "-compressdwarf=false -linkmode external -extldflags '${LDFLAGS}' \
        -X ${_uri}/${pkgname}/internal/version.Version=${pkgver} \
        -X ${_uri}/${pkgname}/internal/version.Commit=$(git rev-parse HEAD) \
        -X ${_uri}/${pkgname}/internal/version.Date=$(date -u '+%Y%m%d-%H:%M:%S' --date=@${SOURCE_DATE_EPOCH})" \
        -o "${outname}" \
        "./${e}/${pkgname}"
    done
}

check() {
  cd "${GOPATH}/src/${_uri}/${pkgname}"
  TMPDIR="${GOPATH}/tmp" go test -modcacherw -race ./...
}

package() {
  cd "${pkgname}-${pkgver}"
  install -Dm0644 "LICENSE.txt" -t "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm0755 "${pkgname}" -t "${pkgdir}/usr/bin"
  install -Dm0755 "${pkgname}.so" -t "${pkgdir}/usr/lib/openvpn/plugins"
  install -Dm0644 "${pkgname}.h" -t "${pkgdir}/usr/include"

  pushd "packaging"
  install -Dm0644 "etc/${pkgname}/config.yaml" -t "${pkgdir}/etc/${pkgname}"
  install -Dm0644 "etc/sysconfig/${pkgname}" -t "${pkgdir}/etc/conf.d"
  install -Dm0644 "usr/lib/systemd/system/${pkgname}.service" -t "${pkgdir}/usr/lib/systemd/system"
  install -Dm0644 "usr/lib/sysusers.d/${pkgname}.conf" -t "${pkgdir}/usr/lib/sysusers.d"
}
