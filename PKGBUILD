# Maintainer: devome <evinedeng@hotmail.com>

_reponame=mdcz
pkgname="${_reponame}-server"
pkgver=0.25.4
pkgrel=2
pkgdesc="Media metadata scraper (server)"
arch=('x86_64' 'aarch64')
url="https://github.com/ShotHeadman/${_reponame}"
license=("GPL-3.0-or-later")
backup=("etc/conf.d/${_reponame}")
depends=("nodejs")
makedepends=("npm" "pnpm")
source=("${_reponame}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz"
        "${_reponame}.service"
        "${_reponame}.sysusers"
        "${_reponame}u.service")
sha256sums=('94972ad4825d42b2f1ffb8147b6657cde592ee17d67b435b7bbe088e54f1dfdd'
            'e5ef8c4e604874891257e57e9c6702f81e35562c55b7cb8b3ae5279cf5b3c8f7'
            'c80caf8e5dc0ec46f3aefd2b207a2ddf035685874102698196f050afe7719310'
            '0575d91aa4f55390c12ce0b77b82c01bb81566deecfa1efb2624b3e6a0bf0659')

prepare() {
    export ELECTRON_SKIP_BINARY_DOWNLOAD=1
    export ELECTRON_OVERRIDE_DIST_PATH="/usr/lib/$_electron"

    rm -rf "${pkgname}" &>/dev/null
    cd "${_reponame}-${pkgver}"
    sed -i "s|^MDCZ_WEB_DIST_DIR=web|MDCZ_WEB_DIST_DIR=/usr/lib/mdcz/server/web|" apps/server/.env.example
    pnpm install --frozen-lockfile
}

build() {
    cd "${_reponame}-${pkgver}"
    pnpm run package:webui
    rm -rf "release/staging/${_reponame}-${pkgver}/"{systemd,install.*,start.*}
    cp -ar "release/staging/${_reponame}-${pkgver}" "../${pkgname}"
    cd "../${pkgname}"
    npm install --omit=dev --no-audit --no-fund --no-package-lock
    npm install-scripts approve better-sqlite3 impit sharp
    npm rebuild
    find . -type f -name "*.map" -delete
    grep -rl "${srcdir}/${pkgname}" . | xargs -I {} sed -i "s|${srcdir}/${pkgname}|/usr/lib/${_reponame}/server|g" {}
    perl -0777 -pe 's{
        (?:\#.*\n)*
        \#?\s*(?:MDCZ_HOME|MDCZ_CONFIG_DIR|MDCZ_DATA_DIR|MDCZ_DATABASE_PATH)=.*\n
        (?:\n)?
    }{}gx' .env.example > "../${_reponame}.conf"
}

package() {
    install -Dm644 "${_reponame}.conf"     "${pkgdir}/etc/conf.d/${_reponame}"
    install -Dm644 "${_reponame}.service"  "${pkgdir}/usr/lib/systemd/system/${_reponame}.service"
    install -Dm644 "${_reponame}.sysusers" "${pkgdir}/usr/lib/sysusers.d/${_reponame}.conf"
    install -Dm644 "${_reponame}u.service" "${pkgdir}/usr/lib/systemd/user/${_reponame}.service"
    install -dm755                         "${pkgdir}/usr/lib/${_reponame}"
    cp -a -r --preserve=mode "${pkgname}"  "${pkgdir}/usr/lib/${_reponame}/server"
}
