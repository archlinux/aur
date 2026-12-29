# Maintainer: Byeonghoon Yoo <bhyoo@bhyoo.com>

pkgname=paseo-cli-bun
_pkgname=cli
_npmscope=@getpaseo
pkgver=0.23.0
pkgrel=1
pkgdesc='Command-line interface for controlling Paseo AI coding agents, using Bun runtime'
arch=('x86_64' 'aarch64')
url='https://github.com/getpaseo/paseo/tree/main/packages/cli'
license=('Apache-2.0')
depends=('bun' 'bash' 'glibc' 'gcc-libs')
makedepends=('npm')
optdepends=('mistral-vibe: Mistral Vibe provider via vibe-acp')
provides=('paseo')
conflicts=('paseo' 'paseo-bin' 'paseo-cli')
source=("${_pkgname}-${pkgver}.tgz::https://registry.npmjs.org/${_npmscope}/${_pkgname}/-/${_pkgname}-${pkgver}.tgz"
        "LICENSE-${pkgver}::https://raw.githubusercontent.com/getpaseo/paseo/fc41231441ead66050e0158499a823b1e9ffa8d0/LICENSE")
noextract=("${_pkgname}-${pkgver}.tgz")
sha256sums=('c8e9b56dc81130c1b1948d69d0a7331d574e0b747aed6b745e11e215f4c3dfe3'
            '79d5aedce6aa0adc547336dc1bd34c5cc9308ba110fac7079ed97515ee573ad3')
options=('!strip' '!debug')

package() {
    npm install \
        --omit=dev \
        --include=optional \
        --no-audit \
        --no-fund \
        --cache "${srcdir}/npm-cache" \
        --prefix "${pkgdir}/usr/lib/${pkgname}" \
        "${srcdir}/${_pkgname}-${pkgver}.tgz"

    rm -f "${pkgdir}/usr/lib/${pkgname}/package.json" \
        "${pkgdir}/usr/lib/${pkgname}/package-lock.json"
    grep -rlZ '^#!.*node' "${pkgdir}/usr/lib/${pkgname}/node_modules" \
        | xargs -0 -r sed -i '1{/^#!/d}'

    install -Dm755 /dev/stdin "${pkgdir}/usr/bin/paseo" <<'WRAPPER'
#!/bin/sh
exec /usr/bin/bun /usr/lib/paseo-cli-bun/node_modules/@getpaseo/cli/bin/paseo "$@"
WRAPPER

    rm -rf "${pkgdir}/usr/lib/${pkgname}/etc" \
        "${pkgdir}/usr/etc"

    case "${CARCH}" in
        x86_64) _node_pty_prebuild=linux-x64 ;;
        aarch64) _node_pty_prebuild=linux-arm64 ;;
    esac
    while IFS= read -r -d '' _pty_prebuilds; do
        find "$_pty_prebuilds" -mindepth 1 -maxdepth 1 -type d \
            ! -name "${_node_pty_prebuild}" -exec rm -rf {} +
    done < <(find "${pkgdir}/usr/lib/${pkgname}/node_modules" -type d \
        -path '*/node-pty/prebuilds' -print0)


    chmod -R go-w "${pkgdir}/usr"
    find "${pkgdir}/usr" -type d -exec chmod 755 {} +
    chown -R root:root "${pkgdir}"

    install -Dm644 "${srcdir}/LICENSE-${pkgver}" \
        "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
