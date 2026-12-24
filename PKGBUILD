# Maintainer: czyt <czytcn@gmail.com>
#
# Upstream ships the desktop client as self-contained binaries: the NSH runtime
# and the UI are compiled into the executables, so no bundle directory is
# needed. The repository also tags core-v*/android-v* releases that carry the
# same Linux tarballs, so the updater only follows desktop-v* tags.
pkgname=yunn-client-bin
pkgver=0.3.23
pkgrel=1
pkgdesc='韵声 Yunn 自托管音乐系统的桌面客户端，含命令行与独立播放器，支持 x86_64 与 aarch64'
arch=('x86_64' 'aarch64')
url='https://ca-x.github.io/yunn-web/'
license=('AGPL-3.0-only')
depends=('glibc' 'alsa-lib' 'gtk4')
provides=('yunn-client')
conflicts=('yunn-client')
options=('!strip' '!debug')

_amd64="yunn-client-linux-amd64.tar.gz"
_arm64="yunn-client-linux-arm64.tar.gz"
source=("LICENSE-${pkgver}::https://raw.githubusercontent.com/ca-x/yunn-web/desktop-v${pkgver}/public/LICENSE"
        tech.yunn.desktop.desktop
        tech.yunn.desktop.svg)
source_x86_64=("yunn-client-${pkgver}-x86_64.tar.gz::https://github.com/ca-x/yunn-web/releases/download/desktop-v${pkgver}/${_amd64}")
source_aarch64=("yunn-client-${pkgver}-aarch64.tar.gz::https://github.com/ca-x/yunn-web/releases/download/desktop-v${pkgver}/${_arm64}")
# Both tarballs use the same flat file names, so extract only the one for the
# architecture being built.
noextract=("yunn-client-${pkgver}-x86_64.tar.gz" "yunn-client-${pkgver}-aarch64.tar.gz")
sha256sums=('8486a10c4393cee1c25392769ddd3b2d6c242d6ec7928e1414efff7dfb2f07ef'
            '8a30c16a3be8f10280f6ef5ea45163f54a67e60e21ff466be6ad2a385cf84b2b'
            '2b5254df579b283d5cac21f02de89d58534e9b333f00925ebebab023b705ef25')
sha256sums_x86_64=('d6dfdc7bca25f5442043bf247d2c5af0c85fb5f04e60c3c61079e2a1dc9c1d70')
sha256sums_aarch64=('65a4b29629fbd785a85d9b166aeb90da240bd7b46c10863263659a03bcffe036')

package() {
    local tarball="yunn-client-${pkgver}-${CARCH}.tar.gz"
    local app="${srcdir}/app-${CARCH}"
    install -dm755 "${app}"
    bsdtar --no-same-owner -xf "${srcdir}/${tarball}" -C "${app}"

    # yunn-desktop is the GTK 4 player, yunn-client the pairing/CLI front end
    # and yunn-play a standalone local file player.
    for bin in yunn-client yunn-desktop yunn-play; do
        install -Dm755 "${app}/${bin}" "${pkgdir}/usr/bin/${bin}"
    done

    install -Dm644 "${srcdir}/tech.yunn.desktop.desktop" \
        "${pkgdir}/usr/share/applications/tech.yunn.desktop.desktop"
    install -Dm644 "${srcdir}/tech.yunn.desktop.svg" \
        "${pkgdir}/usr/share/icons/hicolor/scalable/apps/tech.yunn.desktop.svg"

    # User-facing documentation ships inside the release archive.
    for doc in desktop.md core.md bridge.md; do
        install -Dm644 "${app}/${doc}" "${pkgdir}/usr/share/doc/${pkgname}/${doc}"
    done

    # License texts for the bundled third-party audio and runtime libraries.
    install -Dm644 "${srcdir}/LICENSE-${pkgver}" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
    for notice in nsh-icon.txt nsh-icon-lucide.txt quickjs.txt opus-pure.txt dsp.txt symphonia-add-ons.txt; do
        install -Dm644 "${app}/${notice}" "${pkgdir}/usr/share/licenses/${pkgname}/${notice}"
    done
}
