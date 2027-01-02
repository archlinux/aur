# Maintainer: taotieren <admin@taotieren.com>

pkgname=autofilm-git
pkgver=4.1.0.r1.g32a4bcb
pkgrel=1
pkgdesc="A small project to provide Strm direct-link playback for Emby and Jellyfin servers, recommended for use with MediaWarp."
arch=($CARCH)
url="https://github.com/zian-yan/AutoFilm"
license=('LicenseRef-AutoFilm')
provides=(${pkgname%-git})
conflicts=(${pkgname%-git})
#replaces=(${pkgname})
depends=(
    libgcc_s.so
)
makedepends=(
    git
    rust
)
optdepends=(
    'openlist: A new AList Fork to Anti Trust Crisis'
    'mediawarp: EmbyServer API Optimization: Optimize playback of Strm files, customize the front-end style, customize the allowed access to the client, embedded scripts, work with Alist to realize Emby playback of web resources, recommended to use with AutoFilm.'
    'emby-server: Bring together your videos, music, photos, and live television'
    'jellyfin-server: Jellyfin server backend'
)
backup=(etc/${pkgname%-git}/config.yaml etc/${pkgname%-git}/web.yaml)
options=('!strip' '!debug' '!lto')
# install=${pkgname}.install
source=(
    "${pkgname}::git+${url}.git"
    "${pkgname%-git}.service"
)
sha256sums=('SKIP'
            'c11956132e0b6d715eaeb24e732a0634779ef24b5ed409de21afdbc05df9e508')

pkgver() {
    cd "${srcdir}/${pkgname}"
    (
        set -o pipefail
        git describe --exclude=push --exclude=pre-release --long --tag --abbrev=7 2>/dev/null | sed 's/^v//g;s/\([^-]*-g\)/r\1/;s/-/./g' ||
            printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
    )
}

prepare() {
    git -C "${srcdir}/${pkgname}" clean -dfx
}

build() {
    cd "${srcdir}/${pkgname}/autofilm"

    cargo build --release --locked
}

package() {
    cd "${srcdir}/${pkgname}"

    install -vDm755 "autofilm/target/release/${pkgname%-git}" -t "$pkgdir/usr/bin/"
    install -vDm644 "autofilm/config/config.example.yaml" "${pkgdir}/etc/${pkgname%-git}/config.yaml"
    install -vDm644 "autofilm/config/web.example.yaml" "${pkgdir}/etc/${pkgname%-git}/web.yaml"
    install -vDm644 "autofilm/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}/"
    install -vDm644 "${srcdir}/${pkgname%-git}.service" -t "${pkgdir}/usr/lib/systemd/system/"
}
