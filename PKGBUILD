# Maintainer: logan_reed <liulingzhang.work@icloud.com>

# 跟踪 zhl-HFUT/vtype-linux 的 main 分支：上游无 tag、无 release，版本只能由
# commit 推导。
pkgname=vtype-linux-git
pkgver=r120.c1cb167
pkgrel=1
pkgdesc="Run WeChat input method's official Android engine under Fcitx5"
arch=('x86_64' 'aarch64')
url="https://github.com/zhl-HFUT/vtype-linux"
license=('GPL-3.0-or-later')
depends=('fcitx5' 'python' 'python-cryptography' 'snappy')
# 插件在非 aarch64 主机上按名字找 `qemu-aarch64-static`；Arch 的 qemu-user 只提供
# `qemu-aarch64`，缺这个链接时引擎静默起不来（见下方 package() 的符号链接）
depends_x86_64=('qemu-user')
makedepends=('git' 'cmake' 'clang' 'ninja' 'patchelf' 'e2fsprogs' 'unzip')
# NDK 只在 x86_64 上走 AUR：android-ndk 的 PKGBUILD 只声明 arch=('x86_64')，
# ARM 主机连 pacman -U 都会拒绝；aarch64 由 build() 按需下载归档。
makedepends_x86_64=('android-ndk')
optdepends=(
    'fcitx5-configtool: configure the input method and its options'
    'nodejs: pair with a phone or Mac; the setup helper installs @mkdir700/wxc via npm'
    'opus: voice input encoding'
    'leveldb: offline dictionary tools'
    'xclip: clipboard sync on X11'
    'wl-clipboard: clipboard sync on Wayland'
    'python-gobject: PNG/JPEG clipboard sync on X11'
)
provides=('vtype-linux')
# fcitx5-wetypex 与本包都把微信输入法引擎接进 Fcitx5，同时启用会出现两个
# 「微信拼音」输入法项并争用同一份引擎数据，不能共存
conflicts=('vtype-linux' 'fcitx5-wetypex')
options=('!strip' '!debug')

# 引擎本体（libwxhld_jni.so 等）与词库归腾讯所有，不随包分发：首次运行
# `vtype-setup` 从官方服务器下载 APK、校验固定 SHA-256，再在本机打补丁。
# 这里只打包本项目自己的 ARM64 宿主、Python 代理与 Fcitx5 插件。
#
# 工具链来源按架构分开：
#   - x86_64：AUR android-ndk（/opt/android-ndk），不下载任何 NDK 归档
#   - aarch64：AUR android-ndk 的包架构只声明 x86_64，装不上；由 build() 下载
#     NDK 归档，用系统 clang 配该归档的 target sysroot 交叉编译
# AOSP bionic 运行时两种架构都需要，AUR 无对应包，作为共用数据源放 source。
#
# NDK 归档不进 source 数组：makepkg 会为通用 source 的每一项下载一次，
# 而 source_<arch> 不能覆盖通用 source。只在 aarch64 分支按需下载并校验。
_ndk_zip='android-ndk-r27c-linux.zip'
_ndk_url='https://dl.google.com/android/repository/android-ndk-r27c-linux.zip'
_ndk_sha256='59c2f6dc96743b5daf5d1626684640b20a6bd2b1d85b13156b90333741bad5cc'

source=("${pkgname}::git+${url}.git"
        "arm64-v8a-28_r02.zip::https://dl.google.com/android/repository/sys-img/android/arm64-v8a-28_r02.zip"
        "vtype-setup.py")
b2sums=('SKIP'
        '5d47fd55c048b6b39c45ae3299bf3d861b46ff1268ca8f1b2be20ee57ed745ee9d7758b9762d919ccd29cab439a16b8534b01e03de5cf5419de47a48b103532f'
        '2f4fe2fde1fd3210d753af9750ea45887eff26d013f53cd0ec0b9ce091c7470b43f2782e23f086025074df4f2dd1f78a9ea4faa43f24084361f5454139c5131c')
makedepends_aarch64=('curl')

_ndk() {
    if [[ "${CARCH}" == 'x86_64' ]]; then
        local ndk=/opt/android-ndk
        [[ -f "${ndk}/source.properties" ]] || {
            echo "缺少 Android NDK：paru -S android-ndk" >&2
            return 1
        }
        printf '%s' "${ndk}"
        return
    fi
    local zip="${srcdir}/${_ndk_zip}"
    if [[ ! -f "${zip}" ]]; then
        curl -fL --retry 3 -o "${zip}.part" "${_ndk_url}"
        mv "${zip}.part" "${zip}"
    fi
    echo "${_ndk_sha256}  ${zip}" | sha256sum -c - >/dev/null || {
        echo "NDK 归档校验失败：${zip}" >&2
        return 1
    }
    local ndk="${srcdir}/android-ndk-r27c"
    [[ -d "${ndk}" ]] || unzip -q "${zip}" -d "${srcdir}"
    printf '%s' "${ndk}"
}

# 交叉编译用的 sysroot 与 clang resource-dir：
# AUR 版 NDK 在根下直接给出 sysroot/；官方 zip 多一层 toolchains/llvm/prebuilt/<host>/
_ndk_sysroot() {
    local ndk=$(_ndk) || return 1
    if [[ -d "${ndk}/sysroot" ]]; then
        printf '%s' "${ndk}/sysroot"
    else
        printf '%s/toolchains/llvm/prebuilt/linux-x86_64/sysroot' "${ndk}"
    fi
}

pkgver() {
    cd "${pkgname}"
    local count sha
    # 浅克隆拿不到完整计数，退化用 0，短 SHA 仍能区分构建
    count=$(git rev-list --count HEAD 2>/dev/null || echo 0)
    sha=$(git rev-parse --short=7 HEAD)
    printf 'r%s.%s' "${count}" "${sha}"
}

prepare() {
    cd "${srcdir}/${pkgname}"
    # 上游 prepare_bionic.sh 会自行下载：AUR 构建机无网络，先放校验过的副本。
    mkdir -p .deps/aosp
    cp "${srcdir}/arm64-v8a-28_r02.zip" .deps/aosp/
}

build() {
    cd "${srcdir}/${pkgname}"
    local ndk clang target='--target=aarch64-linux-android28'
    # harness 编译带调试信息；不重映射时构建目录会写进 .debug_str，
    # makepkg 会报“包含对 $srcdir 的引用”
    local prefix_map="-fdebug-prefix-map=${srcdir}/${pkgname}=/usr/src/debug/${pkgname}"
    ndk=$(_ndk)
    if [[ "${CARCH}" == 'x86_64' ]]; then
        clang="${ndk}/toolchains/llvm/prebuilt/linux-x86_64/bin/clang"
    else
        # ARM 主机上 NDK 自带的 prebuilt clang 是 x86_64 ELF，无法执行；
        # 系统 clang 加同一份 target sysroot，产物同为 android28 目标文件。
        local sysroot resource
        sysroot=$(_ndk_sysroot)
        resource=$(dirname "${sysroot}")/lib/clang/18
        clang="clang ${target} --sysroot=${sysroot} -resource-dir=${resource}"
    fi
    export ANDROID_NDK_HOME="${ndk}"

    # scripts/20_build.sh 硬编码 prebuilt clang，按它的定义逐个产出，工具链可替换
    bash scripts/prepare_bionic.sh runtime/sysroot
    mkdir -p runtime harness
    ${clang} ${target} -shared -fPIC -O2 -Wl,-soname,libandroid.so \
        -o runtime/libandroid.so shim/libandroid.c
    ${clang} ${target} -O0 -g "${prefix_map}" -o harness/jinterop harness/jinterop.c -ldl
    ${clang} ${target} -shared -fPIC -O2 -Wall -o runtime/libwetype-cloud.so cloud/cloud_net.c

    cd fcitx5-wetype
    cmake -S . -B build -DCMAKE_BUILD_TYPE=Release \
        -DWETYPE_PYTHON_EXECUTABLE=/usr/bin/python3
    cmake --build build --parallel "$(nproc)"
}

check() {
    cd "${srcdir}/${pkgname}/fcitx5-wetype"
    ctest --test-dir build --output-on-failure
}

package() {
    cd "${srcdir}/${pkgname}"
    local eng="${pkgdir}/usr/lib/wetype-ime/arm64"

    install -d "${eng}/lib" "${eng}/dicts" "${eng}/cloud" "${eng}/scripts" \
        "${pkgdir}/usr/bin" \
        "${pkgdir}/usr/lib/fcitx5" \
        "${pkgdir}/usr/share/fcitx5/addon" \
        "${pkgdir}/usr/share/fcitx5/inputmethod" \
        "${pkgdir}/usr/share/icons/hicolor/256x256/apps" \
        "${pkgdir}/usr/share/doc/wetype-ime" \
        "${pkgdir}/usr/share/licenses/${pkgname}"

    install -m755 harness/jinterop "${eng}/wetype-harness"
    install -m755 runtime/libwetype-cloud.so "${eng}/libwetype-cloud.so"
    install -m644 runtime/libandroid.so "${eng}/lib/libandroid.so"

    # aarch64 不用 QEMU：装包时把解释器指向包内 bionic linker64，直接原生执行
    if [[ "${CARCH}" == 'aarch64' ]]; then
        patchelf --set-interpreter /usr/lib/wetype-ime/arm64/sysroot/system/bin/linker64 \
            "${eng}/wetype-harness"
    else
        # 插件只认 `qemu-aarch64-static`（上游随 AppImage 打包静态 QEMU 时的命名）。
        # Arch 的 qemu-user 提供 qemu-aarch64，用绝对路径链接避免依赖 PATH。
        ln -s /usr/bin/qemu-aarch64 "${eng}/qemu-aarch64-static"
    fi

    install -m644 cloud/实时云桥接.py "${eng}/cloud_proxy.py"
    cp -a cloud/*.py "${eng}/cloud/"
    find "${eng}/cloud" -name '__pycache__' -prune -exec rm -rf {} + 2>/dev/null || true
    rm -f "${eng}/cloud/cloud_net.c"
    install -m755 scripts/wetype-cloud.py "${eng}/wetype-cloud.py"
    install -m644 src/wetype-ime-demo.sh "${eng}/wetype-ime-demo.sh"

    # 安装期下载/校验/打补丁脚本：在用户机器上运行，只依赖 python3
    for f in prepare_assets.sh fetch_apk.py 10_patch_libs.sh 17_disable_scan_sig.py \
             21_fake_appender.py test_bionic_daemon.py; do
        install -m755 "scripts/${f}" "${eng}/scripts/${f}"
    done
    # prepare_assets.sh 按脚本所在目录的上一级找 python 入口，包内布局与源码树不同
    install -m755 scripts/wetype-cloud.py "${eng}/scripts/wetype-cloud.py"

    cp -a runtime/sysroot "${eng}/sysroot"

    install -m755 fcitx5-wetype/build/libfcitx5-wetype.so \
        "${pkgdir}/usr/lib/fcitx5/libfcitx5-wetype.so"
    install -m644 fcitx5-wetype/wetype-addon.conf \
        "${pkgdir}/usr/share/fcitx5/addon/wetype.conf"
    install -m644 fcitx5-wetype/wetype-im.conf \
        "${pkgdir}/usr/share/fcitx5/inputmethod/wetype-im.conf"
    install -m644 assets/wetype-ime.png \
        "${pkgdir}/usr/share/icons/hicolor/256x256/apps/wetype-ime.png"

    install -m644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
    install -m644 licenses/Apache-2.0.txt "${pkgdir}/usr/share/doc/wetype-ime/"
    install -m644 licenses/jni/README.md "${pkgdir}/usr/share/doc/wetype-ime/JNI-SOURCE.md"
    install -m644 runtime/sysroot/NOTICE "${pkgdir}/usr/share/doc/wetype-ime/bionic-NOTICE"

    install -Dm755 /dev/stdin "${pkgdir}/usr/bin/vtype-demo" <<'EOF'
#!/bin/bash
WETYPE_ENGINE_DIR=/usr/lib/wetype-ime/arm64 \
    exec bash /usr/lib/wetype-ime/arm64/wetype-ime-demo.sh "$@"
EOF
    install -Dm755 "${srcdir}/vtype-setup.py" "${pkgdir}/usr/bin/vtype-setup"
    install -Dm755 /dev/stdin "${pkgdir}/usr/bin/vtype-cloud" <<'EOF'
#!/bin/bash
# 上游 `wetype-cloud enable` 在非 x86_64 上直接报错（其 ARM64 云路线未经上游验证）。
# 本包不解除该守卫：只验证过 aarch64 的本地输入与引擎自检，配对/词库同步仍需实测。
exec /usr/bin/python3 /usr/lib/wetype-ime/arm64/wetype-cloud.py "$@"
EOF
}
