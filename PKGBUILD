# Maintainer: Benedick Montales <montales.benedick@gmail.com>
pkgname=vlang-weekly-bin
pkgver=weekly.2026.50
pkgrel=1
pkgdesc='Simple, fast, safe, compiled language for developing maintainable software (weekly build)'
arch=('x86_64')
url='https://vlang.io'
license=('MIT')
depends=('glibc' 'libx11' 'sqlite')
optdepends=(
    'glfw: Needed for graphics support'
    'freetype2: Needed for graphics support'
    'openssl: Needed for http support'
)
conflicts=('vlang' 'vlang-bin' 'vlang-git' 'vlang-nightly-bin')
provides=('vlang')
replaces=('vlang-nightly-bin')
install=vlang-weekly-bin.install
options=(!debug)
source=("vlang-weekly-bin::https://github.com/vlang/v/releases/download/${pkgver}/v_linux.zip")
sha256sums=('4d0a715a2aaf048249138f030771e550102efe4525cb259ef71e5e2c3b7cad29')

prepare() {
    cd "${srcdir}/v"
    # Disable v up to prevent conflicts with package manager
    echo "println('v up is disabled; use your AUR helper to update vlang-weekly-bin instead.')" > 'cmd/tools/vup.v'
}

build() {
    cd "${srcdir}/v"
    # Pre-built binary, just build the tools using gcc instead of tcc
    VFLAGS="-cc gcc" ./v build-tools
}

package() {
    cd "${srcdir}/v"

    # Create directories
    install -d "${pkgdir}/usr/lib/vlang"
    install -d "${pkgdir}/usr/share/licenses/${pkgname}"
    install -d "${pkgdir}/usr/bin"
    install -d "${pkgdir}/usr/share/vlang"

    # Install license
    install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"

    # Install the v compiler
    install -Dm755 v "${pkgdir}/usr/lib/vlang/v"

    # Copy vlib, cmd, thirdparty
    cp -a vlib "${pkgdir}/usr/lib/vlang/"
    cp -a cmd "${pkgdir}/usr/lib/vlang/"
    cp -a thirdparty "${pkgdir}/usr/lib/vlang/"

    # thirdparty/tcc ships as 0700, which would hide the bundled tcc from every
    # user but root. cp -a keeps that mode, so reset it and let `v -cc tcc` keep
    # working without a system C compiler.
    chmod -R a+rX "${pkgdir}/usr/lib/vlang/thirdparty/tcc"

    # Copy examples to share
    [[ -d examples ]] && cp -a examples "${pkgdir}/usr/share/vlang/"

    # Copy v.mod if exists
    [[ -f v.mod ]] && cp v.mod "${pkgdir}/usr/lib/vlang/"

    # GNUmakefile marks the source tree root, which the compiler needs to find
    # its vlib folder for tools such as v fmt, v test and v new
    install -Dm644 GNUmakefile "${pkgdir}/usr/lib/vlang/GNUmakefile"

    # Create symlink
    ln -s /usr/lib/vlang/v "${pkgdir}/usr/bin/v"

    # Disable autorecompilation
    touch "${pkgdir}/usr/lib/vlang/cmd/tools/.disable_autorecompilation"
}
