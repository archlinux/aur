# Maintainer: uwuclxdy
# Contributor: Mikhail Babynichev <i@kotrik.ru>

_pkgbase=tosu

pkgname=${_pkgbase}-git
pkgver=4.27.0.r15.gb8008fa6
pkgrel=1
pkgdesc="Memory reader and PP counters provider for osu! and osu! Lazer - git version"
arch=('x86_64')
url="https://github.com/tosuapp/tosu"
license=('LGPL-3.0-only')
depends=('bash' 'glibc' 'libgcc' 'libstdc++')
makedepends=('git' 'npm' 'pnpm' 'nodejs>=24' 'python' 'gcc')
provides=("${_pkgbase}")
conflicts=("${_pkgbase}")
options=("!strip")
install=notice.install
source=("${_pkgbase}::git+${url}.git"
        "notice.install"
        "tosu-bin.sh"
        "tosu.service"
        "tosu-system.service"
        "fix-read-file.patch")
sha256sums=('SKIP'
            'd136dbbe6fdef9a0eb35024d73cca90790dcad360705378e2c4ff3a6df0cba60'
            '796b7491a83dca38a2152f271b6c6c000e991f0a6bd0a46d41a4e138351e5604'
            '7ba227eab0e0eb18f4a56d9cc5436b73755b62ebdc8505166e384be1cee59fe1'
            '3c426f6adaea693bb1ff684a2fe0bdc68e8a4b7feb1d498a872dbfc9e94e2c8a'
            '9cdcda6b05b347b69905e5aa724cc24378047652bf4f1af39afd6d8a4240d4f6')

pkgver() {
    cd "${_pkgbase}"
    git describe --long --tags | sed 's/^v//;s/_/./;s/\([^-]*-g\)/r\1/;s/-/./g'
}

prepare() {
    cd "${_pkgbase}"
    export MAKEFLAGS=""
    # Drop once https://github.com/tosuapp/tosu/pull/754 is merged. This builds upstream's
    # newest commit, so the patch has to be skippable on the day that happens.
    if patch -p1 --dry-run --forward --fuzz=0 -s -i "${srcdir}/fix-read-file.patch" >/dev/null 2>&1; then
        patch -p1 --forward --fuzz=0 -i "${srcdir}/fix-read-file.patch"
    else
        echo "fix-read-file.patch does not apply cleanly; skipping (upstream may have fixed read_file())"
    fi
}

build() {
    cd "${_pkgbase}"
    export MAKEFLAGS=""
    export CXXFLAGS="${CXXFLAGS} -Wno-error=format-security"
    pnpm install --frozen-lockfile
    pnpm run build:linux
}

package() {
    cd "${_pkgbase}"
    install -Dm755 "packages/tosu/dist/tosu" "${pkgdir}/opt/tosu/tosu"
    install -Dm755 "${srcdir}/tosu-bin.sh" "${pkgdir}/usr/bin/tosu"
    install -Dm644 "${srcdir}/tosu.service" "${pkgdir}/usr/lib/systemd/user/tosu.service"
    install -Dm644 "${srcdir}/tosu-system.service" "${pkgdir}/usr/lib/systemd/system/tosu.service"
}
