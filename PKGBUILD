# Maintainer: Byeonghoon Yoo <bhyoo@bhyoo.com>

pkgname=vercel-node
_pkgname=vercel
pkgver=69.10.0
pkgrel=1
pkgdesc='Command-line interface for Vercel'
# Native payloads are available for x86_64 and aarch64. Add architectures
# only after validating each required prebuilt for that target.
arch=('x86_64' 'aarch64')
url='https://vercel.com'
license=('Apache-2.0')
depends=('nodejs>=22' 'glibc' 'gcc-libs')
makedepends=('npm')
optdepends=('python: local runtime emulation for @vercel/python and @vercel/fun')
provides=("vercel=$pkgver")
conflicts=('vercel')
options=('!strip' '!debug')
source=("${_pkgname}-${pkgver}.tgz::https://registry.npmjs.org/${_pkgname}/-/${_pkgname}-${pkgver}.tgz")
noextract=("${_pkgname}-${pkgver}.tgz")
sha256sums=('c8a69356f0c207ed5d73ca4c8294861f9c2d8681a0066a5a048330a487f798c5')

package() {
    local _stagedir="${srcdir}/${_pkgname}-${pkgver}-stage"

    rm -rf "${_stagedir}"
    mkdir -p "${_stagedir}"
    bsdtar -xf "${srcdir}/${_pkgname}-${pkgver}.tgz" \
        -C "${_stagedir}" \
        --strip-components 1

    # Dev dependencies are temporarily removed because the published manifest
    # names private build-only packages. Restore the upstream manifest after
    # resolving the runtime tree. On Linux the tree is only the glibc native
    # binary: @vercel/cli-support's `os` field excludes Linux.
    cp "${_stagedir}/package.json" "${_stagedir}/package.json.upstream"
    npm pkg delete devDependencies --prefix "${_stagedir}"
    npm install \
        --omit=dev \
        --no-audit \
        --no-fund \
        --ignore-scripts \
        --cache "${srcdir}/npm-cache" \
        --prefix "${_stagedir}"
    mv "${_stagedir}/package.json.upstream" "${_stagedir}/package.json"
    rm -f \
        "${_stagedir}/package-lock.json" \
        "${_stagedir}/node_modules/.package-lock.json"

    install -dm755 \
        "${pkgdir}/usr/bin" \
        "${pkgdir}/usr/lib/node_modules/vercel"
    cp -a "${_stagedir}/." "${pkgdir}/usr/lib/node_modules/vercel/"
    ln -s ../lib/node_modules/vercel/dist/vc.js "${pkgdir}/usr/bin/vercel"
    ln -s ../lib/node_modules/vercel/dist/vc.js "${pkgdir}/usr/bin/vc"
    # npm install may seed an etc/ directory with build-time paths inside
    # the prefix; it is not useful at runtime.
    rm -rf "${pkgdir}/usr/etc"
    # Drop musl prebuilds (Arch is glibc): e.g. @koromix/koffi-linux-x64/musl_x64.
    find "${pkgdir}/usr/lib/node_modules/vercel" -name '*.musl.node' -delete
    find "${pkgdir}/usr/lib/node_modules/vercel" -depth -type d -name '*musl*' -exec rm -rf {} +

    # Install the upstream LICENSE (Apache-2.0) explicitly. The tarball is
    # kept un-extracted by `noextract` above, so pull it out on demand.
    bsdtar -xOf "${srcdir}/${_pkgname}-${pkgver}.tgz" package/LICENSE \
        > "${srcdir}/LICENSE"
    install -Dm644 "${srcdir}/LICENSE" \
        "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"

    # Drop user/group-writable bits that npm install sometimes leaves behind.
    chmod -R go-w "${pkgdir}/usr"
}
