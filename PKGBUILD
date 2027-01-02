# Maintainer: taotieren <admin@taotieren.com>

pkgname=autofilm
_tagname=4.1.0
pkgver="${_tagname//-/+}"
pkgrel=1
pkgdesc="A small project to provide Strm direct-link playback for Emby and Jellyfin servers, recommended for use with MediaWarp."
arch=($CARCH)
url="https://github.com/zian-yan/AutoFilm"
license=('LicenseRef-AutoFilm')
provides=(${pkgname})
conflicts=(${pkgname})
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
backup=(etc/${pkgname}/config.yaml etc/${pkgname}/web.yaml)
options=('!strip' '!debug' '!lto')
# install=${pkgname}.install
source=(
    "${pkgname}::git+${url}.git#tag=v${pkgver}"
    "${pkgname}.service"
)
sha256sums=('9993a61647a1ce603f6b609861285caf9c150b724ddb44a49de9dbe408d1e3f3'
            'c11956132e0b6d715eaeb24e732a0634779ef24b5ed409de21afdbc05df9e508')

prepare() {
    git -C "${srcdir}/${pkgname}" clean -dfx
}

build() {
    cd "${srcdir}/${pkgname}/autofilm"

    cargo build --release --locked
}

package() {
    cd "${srcdir}/${pkgname}"

    install -vDm755 "autofilm/target/release/${pkgname}" -t "$pkgdir/usr/bin/"
    install -vDm644 "autofilm/config/config.example.yaml" "${pkgdir}/etc/${pkgname}/config.yaml"
    install -vDm644 "autofilm/config/web.example.yaml" "${pkgdir}/etc/${pkgname}/web.yaml"
    install -vDm644 "autofilm/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}/"
    install -vDm644 "${srcdir}/${pkgname}.service" -t "${pkgdir}/usr/lib/systemd/system/"
}
