# Maintainer: chise0713 <chise0713 at protonmail dot com>

pkgname=ksud
pkgver=3.3.2
pkgrel=1
pkgdesc='KernelSU userspace cli'
arch=('i686' 'x86_64' 'armv7h' 'aarch64')
url='https://kernelsu.org/'
license=('GPL-3.0-or-later')
makedepends=('cargo')
_srcname='KernelSU'
source=("$_srcname-$pkgver.tar.gz::https://github.com/tiann/$_srcname/archive/v$pkgver.tar.gz"
        "aarch64-android12-5.10_kernelsu_$pkgver.ko::https://github.com/tiann/$_srcname/releases/download/v$pkgver/lkm-aarch64-android12-5.10_kernelsu.ko"
        "aarch64-android13-5.10_kernelsu_$pkgver.ko::https://github.com/tiann/$_srcname/releases/download/v$pkgver/lkm-aarch64-android13-5.10_kernelsu.ko"
        "aarch64-android13-5.15_kernelsu_$pkgver.ko::https://github.com/tiann/$_srcname/releases/download/v$pkgver/lkm-aarch64-android13-5.15_kernelsu.ko"
        "aarch64-android14-5.15_kernelsu_$pkgver.ko::https://github.com/tiann/$_srcname/releases/download/v$pkgver/lkm-aarch64-android14-5.15_kernelsu.ko"
        "aarch64-android14-6.1_kernelsu_$pkgver.ko::https://github.com/tiann/$_srcname/releases/download/v$pkgver/lkm-aarch64-android14-6.1_kernelsu.ko"
        "aarch64-android15-6.6_kernelsu_$pkgver.ko::https://github.com/tiann/$_srcname/releases/download/v$pkgver/lkm-aarch64-android15-6.6_kernelsu.ko"
        "aarch64-android16-6.12_kernelsu_$pkgver.ko::https://github.com/tiann/$_srcname/releases/download/v$pkgver/lkm-aarch64-android16-6.12_kernelsu.ko"
        "aarch64-android17-6.18_kernelsu_$pkgver.ko::https://github.com/tiann/$_srcname/releases/download/v$pkgver/lkm-aarch64-android17-6.18_kernelsu.ko"
        "x86_64-android12-5.10_kernelsu_$pkgver.ko::https://github.com/tiann/$_srcname/releases/download/v$pkgver/lkm-x86_64-android12-5.10_kernelsu.ko"
        "x86_64-android13-5.10_kernelsu_$pkgver.ko::https://github.com/tiann/$_srcname/releases/download/v$pkgver/lkm-x86_64-android13-5.10_kernelsu.ko"
        "x86_64-android13-5.15_kernelsu_$pkgver.ko::https://github.com/tiann/$_srcname/releases/download/v$pkgver/lkm-x86_64-android13-5.15_kernelsu.ko"
        "x86_64-android14-5.15_kernelsu_$pkgver.ko::https://github.com/tiann/$_srcname/releases/download/v$pkgver/lkm-x86_64-android14-5.15_kernelsu.ko"
        "x86_64-android14-6.1_kernelsu_$pkgver.ko::https://github.com/tiann/$_srcname/releases/download/v$pkgver/lkm-x86_64-android14-6.1_kernelsu.ko"
        "x86_64-android15-6.6_kernelsu_$pkgver.ko::https://github.com/tiann/$_srcname/releases/download/v$pkgver/lkm-x86_64-android15-6.6_kernelsu.ko"
        "x86_64-android16-6.12_kernelsu_$pkgver.ko::https://github.com/tiann/$_srcname/releases/download/v$pkgver/lkm-x86_64-android16-6.12_kernelsu.ko"
        "x86_64-android17-6.18_kernelsu_$pkgver.ko::https://github.com/tiann/$_srcname/releases/download/v$pkgver/lkm-x86_64-android17-6.18_kernelsu.ko"
        "ksuinit-aarch64_$pkgver::https://github.com/tiann/$_srcname/releases/download/v$pkgver/ksuinit-aarch64"
        "ksuinit-x86_64_$pkgver::https://github.com/tiann/$_srcname/releases/download/v$pkgver/ksuinit-x86_64"
)
sha512sums=('f8a9def09b01b9cf5f08f7236b84c19a54ab1c3b4b77151109287d0882e3a88f4bdb4199f04aee4a6cc3caa82caf7c246dc0924a5c7a154366386065ad04b66d'
            '88ff6b8cf1c6ef7a3495bc8cf6e1148e2af904bb310627ff66014957625db298a5bb25757073b0f33495e0bc5b0c81b42965612b80698c4314f668b131b2b383'
            'c74d1ffa9744a5b0cbae8f723a21d4270c6d9a201109a5c2a4572291dad79ff4d457d3b3401c3f2f0f9311e8548cd2da54d4e81f7545c1d2911943f601677c48'
            '4cf277531ca838cf75bdcc516aaeee74cdf78eea37867d5dd526d214b987bcfe579df749902348e8abe36d07d6d3927226b87a06b77a0b1f2772109331dde0c7'
            '28f65752c1ed1201a1dcc5508ad2a8b19d0a652dea27abd3ff9fb5d7913a60a47caf03d2aaeecdc49002b42e8765924a71071c40b19847c461214d52ab4f3271'
            'fa53bf40f61eb73d2080b2f09eda67b6c16128dd2abe4497c785f92bc39c91072fc5dfed738c3448240a2cc22ead334ced7676a65fa3d1e74afa75da16af60b6'
            '1154aa34b76456bdfeebec878024d8c3a4efc296f6f60572eac09be50bab1cd9769d96fd7630d45c753d69243c1823c283f508be9ac5e77fa17a1afb034e8ae7'
            '5d95f5e765565624964fa32a1e4f9119c2de2393c2f9c2fd798b6a213d64bf5bad7af8e8630ac346b340cd2c411b6d3ef362f0443383f13e77ddfd406b84d689'
            '2ffb697d56a9e0e94a10f4d163a5f5c5f56156da9872c32dde7e00d7df5734e49dd600f055dbef690b77d4aae989e7c4a5cbb2dc65fdbc5ac2f396761579d78d'
            '83ea56ccb4f99de757d3073b5f389db666f5cf351a9db8928d28343ac0b8c77abc755ce013e0674cb13ff82707abf8690f77d47a8b6b758d027ca809e691b3a1'
            '46d24f9ea565f0f620d9914cdc8aa09ba0371c701b615412a273e195df13dcf426c61f868b28e4aba853d9203b85d9efe1f2c783b46d285f04ad1d20a7bf77a0'
            'e654b56e44612c7d4d2458bc47c00905da3539ea3460b583b01badf9f0ea41d04a1a9ab97fb2e73b5bed573eb20622a4f984fa2f5edc20b218fda0677f7bfa6f'
            '36f0723f023d5291686a89a1926501644e0c05f69740005e1e8512026c56c4e295228bfaacf6e581fe5dc8973dfb1148302ceb3ba7df0eb15ef30a30b9697bad'
            'e22a603f9c5de29720f549935a20921956ca040a2d632ad65331a615261c6a2d627ac7aa3c42195f4bb460d0276d901f594c406025ec1a5fb9138bd070d1251f'
            'ef8a372928b3e035682f49bd154337aaaec450c4cc98fa5b74da14db730957e61ccb5ba989004d739adf5d8e4f64016a1e978e2b33926d3df341ffb2ee2aac75'
            'f73ed18c04f0b1cb09772d95aeb6ce4ddbf5f23f43aa1c540171c8e47c2c78249429800fe93c344c7a6702f16effda8e15b76dbb1f2b7026011a6d002de15742'
            '8a125c3e904affa25da591b1170b68b672d31ff5b146b2a39bbb7d0228af0878476087dd9829f15f394c27fa7d1e7c28bed562bd485486867d3bc42d3cd97e80'
            '8e05f96402681dd68d05786f249f39e5f2a251103e705b87378e5f0940b3e0a2e7041718641994864797908260abdc267e3ef4b957d5ad4bb49b6d793f5cc4b4'
            '1abb2d2a46563090e9b8b31e4ce9a16a6a85dba5130c60b75633e824655964d31601e6f6b03e79850570d3d7c94f8000ae0776c3ebc4419516cc69a625c50aac')
options=(!lto)

prepare() {
    cd "$_srcname-$pkgver/userspace/ksud/"

    export RUSTUP_TOOLCHAIN=stable

    cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"

    for ko in "$srcdir"/*.ko; do
        _ko=${ko##*/}
        _ko=${_ko%_$pkgver.ko}
    
        case $_ko in
        aarch64-*)
            _arch=aarch64
            _ko=${_ko#aarch64-}
            ;;
        x86_64-*)
            _arch=x86_64
            _ko=${_ko#x86_64-}
            ;;
        *)
            printf 'error: unknown architecture prefix: %s\n' "$_ko" >&2
            exit 1
            ;;
        esac
    
        install -v -Dm644 "$ko" "bin/$_arch/$_ko"
    done
    
    for ksuinit in "$srcdir"/ksuinit-*; do
        _ksuinit=${ksuinit##*/}
        _ksuinit=${_ksuinit%_$pkgver}
    
        case $_ksuinit in
        ksuinit-aarch64)
            _arch=aarch64
            ;;
        ksuinit-x86_64)
            _arch=x86_64
            ;;
        *)
            printf 'error: unknown ksuinit architecture: %s\n' "$_ksuinit" >&2
            exit 1
            ;;
        esac
    
        install -v -Dm755 "$ksuinit" "bin/$_arch/ksuinit"
    done

}

build() {
    cd "$_srcname-$pkgver/userspace/ksud/"

    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target

    # workaround: static linking to Rust crate `zstd-sys`'
    # vendored `libzstd.a` library will cause some issue when
    # `options=(lto)` is turned on, so we link dynamically
    # to system zstd library to prevent this from happening
    ## disabled due to the `lz4-sys` does not give us an option
    ## to use system lz4 library, so currently we disable lto
    ## to avoid all the linking issue
    # export ZSTD_SYS_USE_PKG_CONFIG=1

    cargo build --frozen --release --all-features
}

package() {
    cd "$_srcname-$pkgver"

    install -Dm755 "userspace/ksud/target/release/$pkgname"     -t "$pkgdir/usr/bin/"
    install -Dm644 "LICENSE"                                    -t "$pkgdir/usr/share/licenses/$pkgname/"
}
