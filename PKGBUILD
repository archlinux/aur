# Maintainer: czyt <czytcn@gmail.com>
# Upstream publishes an x86_64 bundle only: linux-aarch64/latest.json returns
# 404, so this package does not claim aarch64.
#
# The bundle already contains the compiled Fcitx5 addon and the Qt6 companion.
# Its bundled installer is reused only for per-user setup (independent Rime
# workspace, Fcitx5 profile/theme, systemd user unit), never during makepkg.
pkgname=lazycat-ime-bin
pkgver=0.7.13
pkgrel=1
pkgdesc='懒猫隐私输入法：Fcitx5 输入法插件与 Qt6 语音伴侣，自带雾凇拼音、双拼、五笔等方案'
arch=('x86_64')
url='https://lazycat.cloud/'
license=('LicenseRef-Proprietary')
depends=('glibc' 'fcitx5' 'qt6-base' 'qt6-multimedia' 'librime')
optdepends=(
    'fcitx5-configtool: 图形界面调整输入法顺序与外观'
    'fcitx5-qt: Qt 程序的输入法前端'
    'fcitx5-gtk: GTK 程序的输入法前端'
)
provides=('lazycat-ime')
conflicts=('lazycat-ime')
install="${pkgname}.install"
options=('!strip' '!debug')

# Versioned URL is immutable; its SHA-256 is published in
# linux-x86_64/latest.json and linux-x86_64/lzc-ime-v<version>.json.
_archive="lzc-ime-v${pkgver}.tar.gz"
_bundle="lzc-input-method-v${pkgver}-linux-x86_64"
source=("${_archive}::https://dl.lazycatmicroserver.com/client/lzc-input-method/linux-x86_64/${_archive}")
sha256sums=('e23d47563b08b84fcd2304c0f96bbfd892cf76fee01557fcaaea6df111af02f9')

package() {
    # Prebuilt payload: /usr/bin/{lazycat-ime-installer,lazycat-ime-companion},
    # /usr/lib/fcitx5/lazycat-ime.so, /usr/share/fcitx5/{addon,inputmethod},
    # /usr/share/lazycat-ime dictionaries, user unit, desktop entry.
    cp -a "${srcdir}/${_bundle}/usr/." "${pkgdir}/usr/"

    # The addon is dlopen()ed by fcitx5, so it must stay executable.
    chmod 755 "${pkgdir}/usr/lib/fcitx5/lazycat-ime.so"

    install -Dm644 "${srcdir}/${_bundle}/VERSION" \
        "${pkgdir}/usr/share/lazycat-ime/VERSION"

    # Per-user setup helper. Native components and distro packages are already
    # provided by this package, so both are skipped; the Rime workspace is
    # downloaded by the installer into the user's data directory.
    install -Dm755 /dev/stdin "${pkgdir}/usr/bin/lazycat-ime-setup" <<'EOF'
#!/bin/sh
exec /usr/bin/lazycat-ime-installer -skip-native -skip-packages "$@"
EOF

    install -Dm644 /dev/stdin "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE" <<'EOF'
Proprietary software from Lazy Cat (lazycat.cloud, dl.lazycatmicroserver.com).
License terms: https://lazycat.cloud/
EOF
}
