# Maintainer: taotieren <admin@taotieren.com>
# Maintainer: insmtr <insmtr@insmtr.cn>

pkgname=openlist
pkgver=4.2.10
pkgrel=1
pkgdesc="A new AList Fork to Anti Trust Crisis"
arch=($CARCH)
url="https://github.com/OpenListTeam/OpenList"
license=('AGPL-3.0-only')
depends=()
makedepends=(
    git
    go
    curl
    tar
    gzip
)
provides=(${pkgname})
conflicts=(${pkgname})
backup=('etc/openlist/config.json')
optdepends=('aria2: download by aria2.')
source=("$pkgname::git+https://github.com/OpenListTeam/OpenList.git#tag=v${pkgver}"
    "config.json"
    "openlist.service"
    "openlist.sysusers"
    "openlist.tmpfiles"
    "openlist.install")
install=openlist.install
options=(!debug)
sha256sums=('9395cc2ce19fb25c133d7f9d5046f55f786365cb15906b9813ce105c65737a26'
            '9259caae294aebb88e0e25f83074e090f3581556c05548544739edf88c028537'
            '4bc1ccc08f17f5c9ce0fe7fc600ea9d5e1b034d52a776244c627bc13a3fa401d'
            'fe9c68aa8a6a27477049c839cb5818ba3ddbd88c6813dd2eacea73da70807905'
            'e4f341a876f43b551b67b730aa93dc3a8d2e5f6863ca234852a4389aa64c0aca'
            'e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855')

prepare() {
    git -C "${srcdir}/${pkgname}" clean -dfx
}

build() {
    export CGO_CPPFLAGS="${CPPFLAGS}"
    export CGO_CFLAGS="${CFLAGS}"
    export CGO_CXXFLAGS="${CXXFLAGS}"
    export CGO_LDFLAGS="${LDFLAGS}"
    #     export GOFLAGS="-buildmode=pie -trimpath -mod=readonly -modcacherw"
    export GOFLAGS="-buildmode=pie -trimpath -mod=readonly -modcacherw"
    export GO111MODULE=on
    export GOPROXY=https://goproxy.cn,direct
    cd "${srcdir}/$pkgname"
    echo "Downloading frontend assets..."
    # GitHub 未认证 API 只有 60 次/小时配额，共享出口 IP 常直接 403，
    # 因此改用非 API 端点：releases/latest 的 302 拿版本号、expanded_assets 片段拿资产链接。
    frontend_tag="v${pkgver}"
    if ! curl -fsSL --max-time 20 -o /dev/null -w '%{http_code}' \
        "https://github.com/OpenListTeam/OpenList-Frontend/releases/expanded_assets/${frontend_tag}" | grep -q '^200$'; then
        echo "Frontend release ${frontend_tag} unavailable, falling back to latest"
        frontend_tag=$(curl -fsSL --max-time 20 -o /dev/null -w '%{url_effective}' \
            "https://github.com/OpenListTeam/OpenList-Frontend/releases/latest" | sed 's|.*/tag/||')
    fi
    case "$frontend_tag" in
        ""|*/*) echo "Error: Could not get frontend version info"; exit 1 ;;
    esac
    echo "Frontend version: ${frontend_tag}"
    # 只取标准版 dist（dist-v<版本>），避开 dist-lite-v<版本>。
    asset_path=$(curl -fsSL --max-time 20 \
        "https://github.com/OpenListTeam/OpenList-Frontend/releases/expanded_assets/${frontend_tag}" |
        grep -o '/OpenListTeam/OpenList-Frontend/releases/download/[^"]*openlist-frontend-dist-v[0-9][^"/]*\.tar\.gz' |
        head -1)
    if [ -z "$asset_path" ]; then
        echo "Error: Could not find frontend assets package in ${frontend_tag}"
        exit 1
    fi
    rm -rf public/dist && mkdir -p public/dist
    curl -fsSL --retry 3 "https://github.com${asset_path}" | tar zxf - -C public/dist
    echo "Building OpenList..."
    go build -o ./OpenList \
        -ldflags="-w -s \
        -X 'github.com/OpenListTeam/OpenList/v4/internal/conf.BuiltAt=$(date +'%F %T %z')' \
        -X 'github.com/OpenListTeam/OpenList/v4/internal/conf.GitAuthor=The OpenList Projects Contributors <noreply@openlist.team>' \
        -X 'github.com/OpenListTeam/OpenList/v4/internal/conf.GitCommit=$(git log --pretty=format:"%h" -1)' \
        -X 'github.com/OpenListTeam/OpenList/v4/internal/conf.Version=v${pkgver}' \
        -X 'github.com/OpenListTeam/OpenList/v4/internal/conf.WebVersion=${frontend_tag}'" \
        -tags=jsoniter .
}

package() {
    install -Dm755 ${srcdir}/${pkgname}/OpenList ${pkgdir}/usr/bin/openlist
    install -Dm644 ${srcdir}/openlist.service -t ${pkgdir}/usr/lib/systemd/system/
    install -Dm644 ${srcdir}/config.json -t ${pkgdir}/etc/openlist/
    install -Dm644 ${srcdir}/openlist.sysusers ${pkgdir}/usr/lib/sysusers.d/openlist.conf
    install -Dm644 ${srcdir}/openlist.tmpfiles ${pkgdir}/usr/lib/tmpfiles.d/openlist.conf
}
