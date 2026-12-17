# Maintainer: Sergey Kanafyev <sergeykanafyev@gmail.com>
# Automation: https://github.com/its-me/aur.cake-wallet

pkgname=cake-wallet
pkgver=6.7.0
pkgrel=1
pkgdesc="Open-source, non-custodial, multi-currency wallet for Monero, Bitcoin, Ethereum and more, built from source"
arch=('x86_64')
url="https://github.com/cake-tech/cake_wallet"
license=('MIT')
provides=("${pkgname}")
conflicts=('cake-wallet-bin')
depends=(
    'gcc-libs'
    'glib2'
    'glibc'
    'gtk3'
)
makedepends=(
    'clang'
    'cmake'
    'git'
    'go'
    'ninja'
    'pkgconf'
    'rustup'
    'unzip'
    'which'
    'xz'
    'zip'
)
options=('!lto' '!debug' '!buildflags')
source=(
    "${pkgname}-${pkgver}.tar.gz::https://github.com/cake-tech/cake_wallet/archive/refs/tags/v${pkgver}.tar.gz"
    "flutter::git+https://github.com/flutter/flutter.git"
)
sha256sums=('2ef10725d2115012a0d5239aedc34e34812cc6bd3655f249a27b4a68e529f0b2'
            'SKIP')

# Upstream builds in Docker; everything below mirrors scripts/linux and the
# Linux CI workflow (.github/workflows/pr_test_build_linux.yml).
#
# Network access is needed in prepare() and build(): upstream pins its helper
# repositories (monero_c, torch_dart, reown_flutter) to exact commits inside its
# own scripts, pins ~200 Dart dependencies to git commits, and builds monero_c's
# dependencies (boost, openssl, ...) from downloaded sources. Calling upstream's
# scripts keeps those pins in sync with each release.

_setup_env() {
    # Keep pub, cargo, rustup, go and git config out of the user's real $HOME
    export HOME="${srcdir}/home"
    # Upstream scripts write git URL rewrites with `git config --global`;
    # the environment may point GIT_CONFIG_GLOBAL at /dev/null
    export GIT_CONFIG_GLOBAL="${HOME}/.gitconfig"
    # monero_c applies its patches as commits (git am), which needs an identity
    export GIT_AUTHOR_NAME="makepkg" GIT_AUTHOR_EMAIL="makepkg@localhost"
    export GIT_COMMITTER_NAME="makepkg" GIT_COMMITTER_EMAIL="makepkg@localhost"
    export PUB_CACHE="${HOME}/.pub-cache"
    export CARGO_HOME="${HOME}/.cargo"
    export RUSTUP_HOME="${HOME}/.rustup"
    export GOPATH="${HOME}/go"
    export GOFLAGS="-modcacherw"
    export PATH="${srcdir}/flutter/bin:${PUB_CACHE}/bin:${CARGO_HOME}/bin:${PATH}"
    export FLUTTER_SUPPRESS_ANALYTICS=true
    export DART_SUPPRESS_ANALYTICS=true
    mkdir -p "${HOME}"
    touch "${GIT_CONFIG_GLOBAL}"
}

prepare() {
    _setup_env
    cd "cake_wallet-${pkgver}"

    # Use the exact Flutter version of upstream's builder image
    # (ghcr.io/cake-tech/cake_wallet:debian13-flutter<version>-...)
    local _flutter_ver
    _flutter_ver=$(sed -nE 's/.*-flutter([0-9][0-9.]*)-.*/\1/p' scripts/linux/docker/Dockerfile.base)
    if [[ -z "${_flutter_ver}" ]]; then
        echo "Could not determine the Flutter version from Dockerfile.base" >&2
        return 1
    fi
    git -C "${srcdir}/flutter" checkout -q "${_flutter_ver}"
    flutter --disable-analytics >/dev/null
    flutter config --no-analytics --enable-linux-desktop >/dev/null
    flutter --version

    rustup default stable

    # Git/cargo URL rewrites upstream needs (e.g. an archived boltz-client repo);
    # writes to the isolated $HOME only
    ./scripts/patch_git_sources.sh

    # Helper repositories at the commits pinned by upstream
    ./scripts/prepare_moneroc.sh
    ./scripts/prepare_torch.sh
    ./scripts/prepare_reown.sh

    # monero_c's dependency builder (simplybs) compiles its own llvm-objcopy, whose
    # CMake auto-detects zstd/zlib/libxml2 from the host but then can't see their
    # headers. Upstream's Debian image has none of them, so turn them off. The
    # depends Makefile re-checks out simplybs on every run; fetch it once here
    # and drop that step so the patch sticks.
    pushd scripts/monero_c/contrib/depends >/dev/null
        make simplybs
        sed -i 's/-DLLVM_INCLUDE_TESTS=OFF/& -DLLVM_ENABLE_ZSTD=OFF -DLLVM_ENABLE_ZLIB=OFF -DLLVM_ENABLE_LIBXML2=OFF/' \
            simplybs/packages/native/llvm-objcopy.json
        sed -i 's/^all: simplybs /all: /' Makefile
        if ! grep -q 'LLVM_ENABLE_ZSTD=OFF' simplybs/packages/native/llvm-objcopy.json ||
            grep -q '^all: simplybs' Makefile; then
            echo "Failed to patch monero_c's simplybs llvm-objcopy recipe" >&2
            return 1
        fi
    popd >/dev/null

    # cw_mweb's Dart bindings are generated from libmweb.h, which upstream only
    # produces in its Android NDK build. A host build yields the same header.
    # Litecoin/MWEB is not enabled in the Linux app, so the library itself is unused.
    pushd cw_mweb/go >/dev/null
        CGO_ENABLED=1 go build -buildmode=c-shared \
            -o ../android/src/main/jniLibs/arm64-v8a/libmweb.so .
    popd >/dev/null
    pushd cw_mweb >/dev/null
        # ffigen's libclang doesn't find clang's builtin headers (stddef.h) on its own
        printf "compiler-opts:\n  - '-I%s/include'\n" "$(clang -print-resource-dir)" >> ffigen_config.yaml
        flutter pub get
        dart run ffigen --config ffigen_config.yaml
    popd >/dev/null

    # Zcash is not enabled in the Linux app (no --zcash in scripts/linux/app_config.sh),
    # but linux/CMakeLists.txt installs its library unconditionally. Drop that rule
    # instead of building an unused Rust library.
    sed -i '/^install($/{N;/libwarp_api_ffi\.so/{:a;N;/\n)$/!ba;d}}' linux/CMakeLists.txt
    if grep -q libwarp_api_ffi linux/CMakeLists.txt; then
        echo "Failed to remove the Zcash install rule from linux/CMakeLists.txt" >&2
        return 1
    fi

    # Generate pubspec.yaml and the per-coin proxies for the Linux feature set
    pushd scripts/linux >/dev/null
        source ./app_env.sh cakewallet
        ./app_config.sh
    popd >/dev/null

    flutter pub get
    ./model_generator.sh -j "$(nproc)"
    dart run tool/generate_localization.dart
    # Official builds embed private API keys from upstream's CI secrets; a source
    # build gets generated placeholders instead (see README)
    dart run tool/generate_new_secrets.dart
    ./compile_graphics.sh
}

build() {
    _setup_env
    cd "cake_wallet-${pkgver}"

    # Monero and Wownero wallet libraries (monero_c), loaded at runtime. Same as
    # scripts/linux/build_monero_all.sh, minus its prepare_moneroc.sh call, which
    # would `git reset --hard` monero_c and undo the patch from prepare()
    pushd scripts/monero_c >/dev/null
        local _coin
        for _coin in monero wownero; do
            ./build_single.sh "${_coin}" x86_64-linux-gnu -j"$(nproc)"
        done
    popd >/dev/null

    flutter build linux --release
}

package() {
    cd "cake_wallet-${pkgver}"

    local _bundle="build/linux/x64/release/bundle"

    install -dm755 "${pkgdir}/usr/lib/${pkgname}"
    cp -r "${_bundle}/." "${pkgdir}/usr/lib/${pkgname}/"
    chmod 755 "${pkgdir}/usr/lib/${pkgname}/cake_wallet"

    install -dm755 "${pkgdir}/usr/bin"
    ln -s "/usr/lib/${pkgname}/cake_wallet" "${pkgdir}/usr/bin/${pkgname}"

    sed "s/^Exec=.*/Exec=${pkgname}/" linux/com.cakewallet.CakeWallet.desktop |
        install -Dm644 /dev/stdin "${pkgdir}/usr/share/applications/com.cakewallet.CakeWallet.desktop"
    install -Dm644 assets/images/cakewallet_icon_180.png \
        "${pkgdir}/usr/share/pixmaps/com.cakewallet.CakeWallet.png"

    install -Dm644 LICENSE.md "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
