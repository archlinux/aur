# Maintainer: Mahdi Sarikhani <mahdisarikhani@outlook.com>

pkgname=hiddify
pkgver=6.4.0
_flutter=3.50.3
pkgrel=1
pkgdesc="Multi-platform proxy client based on Sing-box universal proxy tool-chain"
arch=('x86_64')
url="https://github.com/hiddify/hiddify-app"
license=('GPL-3.0-only')
depends=('at-spi2-core'
         'cairo'
         'fontconfig'
         'gdk-pixbuf2'
         'glib2'
         'glibc'
         'gtk3'
         'libayatana-appindicator'
         'libepoxy'
         'libstdc++'
         'libx11'
         'pango'
         'wayland')
makedepends=('chrpath' 'clang' 'cmake' 'fvm' 'gendesk' 'git' 'go' 'ninja')
conflicts=("${pkgname}-next")
replaces=("${pkgname}-next")
source=("git+${url}.git#tag=v${pkgver}"
        "hiddify-core::git+https://github.com/hiddify/hiddify-core.git"
        "hiddify-sing-box::git+https://github.com/hiddify/hiddify-sing-box.git"
        "hiddify-ray2sing::git+https://github.com/hiddify/ray2sing.git"
        "hiddify-amneziawg-go::git+https://github.com/hiddify/amneziawg-go.git"
        "hiddify-gvisor::git+https://github.com/hiddify/gvisor.git"
        "hiddify-hmrd_multi_resolver_dns::git+https://github.com/hiddify/hmrd_multi_resolver_dns.git"
        "hiddify-psiphon-quic-go::git+https://github.com/hiddify/psiphon-quic-go.git"
        "hiddify-psiphon-tls::git+https://github.com/hiddify/psiphon-tls.git"
        "hiddify-quic-go::git+https://github.com/hiddify/quic-go.git"
        "hiddify-sing::git+https://github.com/hiddify/sing.git"
        "hiddify-sing-mux::git+https://github.com/hiddify/sing-mux.git"
        "hiddify-sing-openconnect::git+https://github.com/hiddify/sing-openconnect.git"
        "hiddify-sing-openvpn::git+https://github.com/hiddify/sing-openvpn.git"
        "hiddify-sing-quic::git+https://github.com/hiddify/sing-quic.git"
        "hiddify-sing-sstp::git+https://github.com/hiddify/sing-sstp.git"
        "hiddify-sing-tailscale::git+https://github.com/hiddify/sing-tailscale.git"
        "hiddify-sing-trusttunnel::git+https://github.com/hiddify/sing-trusttunnel.git"
        "hiddify-sing-tun::git+https://github.com/hiddify/sing-tun.git"
        "hiddify-sing-vmess::git+https://github.com/hiddify/sing-vmess.git"
        "hiddify-sing-wireguard::git+https://github.com/hiddify/sing-wireguard.git"
        "hiddify-soar::git+https://github.com/hiddify/soar.git"
        "hiddify-MasterDnsVPN::git+https://github.com/hiddify/MasterDnsVPN.git")
sha256sums=('8cd5935c946795d7273ea2724bd0a8b69c951a4810080131905dc49457fb3a7b'
            'SKIP'
            'SKIP'
            'SKIP'
            'SKIP'
            'SKIP'
            'SKIP'
            'SKIP'
            'SKIP'
            'SKIP'
            'SKIP'
            'SKIP'
            'SKIP'
            'SKIP'
            'SKIP'
            'SKIP'
            'SKIP'
            'SKIP'
            'SKIP'
            'SKIP'
            'SKIP'
            'SKIP'
            'SKIP')

prepare() {
    repo="${pkgname}-app"
    git -C "${repo}" submodule init
    git -C "${repo}" config submodule.hiddify-core.url "${srcdir}/hiddify-core"
    git -C "${repo}" -c protocol.file.allow=always submodule update

    repo="${pkgname}-app/${pkgname}-core"
    git -C "${repo}" submodule init
    git -C "${repo}" config submodule.hiddify-sing-box.url "${srcdir}/hiddify-sing-box"
    git -C "${repo}" config submodule.ray2sing.url "${srcdir}/hiddify-ray2sing"
    git -C "${repo}" -c protocol.file.allow=always submodule update

    repo="${pkgname}-app/${pkgname}-core/${pkgname}-sing-box"
    git -C "${repo}" submodule init
    git -C "${repo}" config submodule.replace/amneziawg-go.url "${srcdir}/hiddify-amneziawg-go"
    git -C "${repo}" config submodule.replace/gvisor.url "${srcdir}/hiddify-gvisor"
    git -C "${repo}" config submodule.replace/hmrd_multi_resolver_dns.url "${srcdir}/hiddify-hmrd_multi_resolver_dns"
    git -C "${repo}" config submodule.replace/psiphon-quic-go.url "${srcdir}/hiddify-psiphon-quic-go"
    git -C "${repo}" config submodule.replace/psiphon-tls.url "${srcdir}/hiddify-psiphon-tls"
    git -C "${repo}" config submodule.replace/quic-go.url "${srcdir}/hiddify-quic-go"
    git -C "${repo}" config submodule.replace/sing.url "${srcdir}/hiddify-sing"
    git -C "${repo}" config submodule.replace/sing-mux.url "${srcdir}/hiddify-sing-mux"
    git -C "${repo}" config submodule.replace/sing-openconnect.url "${srcdir}/hiddify-sing-openconnect"
    git -C "${repo}" config submodule.replace/sing-openvpn.url "${srcdir}/hiddify-sing-openvpn"
    git -C "${repo}" config submodule.replace/sing-quic.url "${srcdir}/hiddify-sing-quic"
    git -C "${repo}" config submodule.replace/sing-sstp.url "${srcdir}/hiddify-sing-sstp"
    git -C "${repo}" config submodule.replace/sing-tailscale.url "${srcdir}/hiddify-sing-tailscale"
    git -C "${repo}" config submodule.replace/sing-trusttunnel.url "${srcdir}/hiddify-sing-trusttunnel"
    git -C "${repo}" config submodule.replace/sing-tun.url "${srcdir}/hiddify-sing-tun"
    git -C "${repo}" config submodule.replace/sing-vmess.url "${srcdir}/hiddify-sing-vmess"
    git -C "${repo}" config submodule.replace/sing-wireguard.url "${srcdir}/hiddify-sing-wireguard"
    git -C "${repo}" config submodule.replace/soar.url "${srcdir}/hiddify-soar"
    git -C "${repo}" config submodule.replace/MasterDnsVPN.url "${srcdir}/hiddify-MasterDnsVPN"
    git -C "${repo}" -c protocol.file.allow=always submodule update

    cd "${pkgname}-app"
    sed -i 's|-Werror|-Wno-error|' linux/CMakeLists.txt

    gendesk -f -n \
        --pkgname "${pkgname}" \
        --pkgdesc "${pkgdesc}" \
        --name "${pkgname^}" \
        --genericname "${pkgname^}" \
        --categories 'Network' \
        --mimetypes 'x-scheme-handler/hiddify;x-scheme-handler/v2ray;x-scheme-handler/v2rayn;x-scheme-handler/v2rayng;x-scheme-handler/clash;x-scheme-handler/clashmeta;x-scheme-handler/sing-box' \
        --startupnotify \
        --custom 'Keywords=Hiddify;Proxy;VPN;V2ray;Nekoray;Xray;Psiphon;OpenVPN;AntiCensorship;'

    fvm use "${_flutter}"
    fvm flutter --disable-analytics
    fvm dart run slang
    fvm dart run build_runner build
}

build() {
    cd "${pkgname}-app"
    (
        cd "${pkgname}-core"
        export CGO_CPPFLAGS="${CPPFLAGS}"
        export CGO_CFLAGS="${CFLAGS}"
        export CGO_CXXFLAGS="${CXXFLAGS}"
        export CGO_LDFLAGS="${LDFLAGS}"
        export GOFLAGS="-trimpath -mod=readonly -modcacherw"
        local ldflags=(
            -linkmode=external
            -checklinkname=0
            -buildid=
            -X "github.com/hiddify/hiddify-core/v2/hcore/buildid.ID=$(uuidgen 2>/dev/null)"
            -X "github.com/hiddify/hiddify-core/v2/hcommon/constants.commit=$(git rev-parse --short=7 HEAD 2>/dev/null)"
            -X "github.com/hiddify/hiddify-core/v2/hcommon/constants.Version=$(git describe --tags --match 'v[0-9]*')"
            -X "github.com/sagernet/sing-box/constant.Version=$(cd hiddify-sing-box && go run ./cmd/internal/read_tag/ --nightly)"
        )
        local tags="$(make NAIVE=0 print-CLI_TAGS)"
        go build -buildmode c-shared -ldflags "${ldflags[*]}" -tags "${tags}" -o bin/lib/hiddify-core.so ./platform/desktop
        CGO_LDFLAGS+=" -L./bin/lib -l:hiddify-core.so -Wl,-rpath,/usr/lib/${pkgname}/lib"
        go build -buildmode pie -ldflags "${ldflags[*]}" -o bin/HiddifyCli ./cmd/bydll
    )
    fvm flutter build linux --release \
        --target lib/main_prod.dart \
        --dart-define "commit=$(git rev-parse --short=7 HEAD 2>/dev/null)" \
        --dart-define "commit_date=$(git log -1 --format=%cd --date=format:%Y/%m/%d_%H:%M HEAD 2>/dev/null)"
    chrpath --replace "/usr/lib/${pkgname}/lib" build/linux/x64/release/bundle/lib/*plugin.so
}

package() {
    cd "${pkgname}-app"
    install -d "${pkgdir}/usr/lib" "${pkgdir}/usr/bin"
    cp -r build/linux/x64/release/bundle "${pkgdir}/usr/lib/${pkgname}"
    ln -s "/usr/lib/${pkgname}/${pkgname}" -t "${pkgdir}/usr/bin"
    install -Dm644 "${pkgname}.desktop" -t "${pkgdir}/usr/share/applications"
    install -Dm644 assets/images/source/ic_launcher_border.png "${pkgdir}/usr/share/pixmaps/${pkgname}.png"
    install -Dm644 linux/packaging/app.hiddify.com.appdata.xml -t "${pkgdir}/usr/share/metainfo"
}
