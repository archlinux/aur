# Maintainer: aarto <aarto@aur.archlinux.org>
pkgbase=mosaico
pkgname=(mosaico mosaicod python-mosaicolabs)
pkgver=0.9.0
pkgrel=1
pkgdesc='The data platform for robotics and physical AI.'
url='https://mosaico.dev/'
license=('Apache-2.0')
arch=('x86_64' 'aarch64')
options=(!lto)
makedepends=(cargo git python-build python-installer python-uv-build)
source=(
    "git+https://github.com/mosaico-labs/mosaico.git#tag=v$pkgver"
    mosaicod.sysusers
    mosaicod.tmpfiles
    mosaicod.toml
    mosaicod.service
    mosaico-cleanup.service
    mosaico-cleanup.timer
    mosaico-store-optimizer.service
    mosaico-store-optimizer.timer
    mosaico-sandbox.conf
)
b2sums=('16e96dc9b7a5c7ff6a34100fd1e604f83ea03b9927fb957e3346e7e987c066fd0d6ed1d2dc5461a519b33e0ac7a3bddc4dad1645bce8b7ef77eb0a27d8bacce9'
        '97b08f65139892c1243aff5cb439fa28226d7be7ce76009244efa0adea8f6e36b956462a29736135d7ad725068585d3de1801c1281cbd81772a4ba6c7574f852'
        'c71f6037b38963cd61f70acd832db0d8d1db25bd70d7674f820eabe59c1b7c400582d9d61c0ac23c2c4d7228a42c7e84ee9b45e08b708fc93418452004a8a5ae'
        'fd9bea9a796a83e5557229ef75875f763662edbfac12663c19fb11502b1670f54d355d29be9a4c498094e1dccff21f7dac11f09af4902c65f2e01208deacf50f'
        '983c11c3fbc2e6f48f7541d7a75bfa79c649003519ca1a3b3d916c90fd42afeb38a666cfba9bfe6d250abee7172af9f8d82f1c262846d517bc187e593efaec04'
        '55ec76921e14a2be8b5cd706c751c40ed459d83fa681fdd1ceeeb530945ac137cf51890f28d69c01bfeaa4e8ce34780ae76a93d46a3339a987b49d5396df00c4'
        'c02942279c20fc0321a23cd2e735aba06a911574d8d95f74bd37285cf95bf1890e01e4fe0c0e310faf3a38017dc8161b350baf3c4fb598c4c98d42d4c02f7c18'
        '19a22ecdc73d018c0fc57597c22dfae305c297900f1cf3b2654e5aafdec258e311a8d304e38c96806dc2e284e0993d0de6ab99f787ce5ce2ae896cc6f83f408c'
        '24699cfa87bc43fbe0c9730f53a4d0dd402dd4eed816c7e9c1d911e73ae07945b13f51e196fadb06df5fdd3a29513ee94d6b0cc33332c15b3032605109d3da28'
        '538bd97bc20a4a2d7fa7fda7d9f91e1b406b7d737480a223109684171511d6f8bb33b8ad3db990801c97b096cf227e786f64911430942cfb938a0ae45c9b8d5c')

prepare() {
    # mosaicod
    cd "${pkgbase}/mosaicod"
    export RUSTUP_TOOLCHAIN=stable
    cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
    # mosaicod
    cd "${pkgbase}/mosaicod"
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    export SQLX_OFFLINE=true
    cargo build --frozen --release

    # SDK
    cd "$srcdir/${pkgbase}/mosaico-sdk-py"
    python -m build --wheel --no-isolation
}

package_mosaicod() {
    depends=(glibc libgcc systemd)
    optdepends=('postgresql: for a local PostgreSQL instance')
    backup=('etc/mosaicod/config.toml')
    install=mosaicod.install

    install -Dm755 "$pkgbase/mosaicod/target/release/mosaicod" -t "$pkgdir/usr/bin/"
    install -Dm644 mosaicod.toml "$pkgdir/etc/mosaicod/config.toml"

    install -Dm644 mosaicod.sysusers "$pkgdir/usr/lib/sysusers.d/mosaicod.conf"
    install -Dm644 mosaicod.tmpfiles "$pkgdir/usr/lib/tmpfiles.d/mosaicod.conf"
    install -Dm644 -t "$pkgdir/usr/lib/systemd/system/" \
        mosaicod.service \
        mosaico-cleanup.service \
        mosaico-cleanup.timer \
        mosaico-store-optimizer.service \
        mosaico-store-optimizer.timer
    install -Dm644 mosaico-sandbox.conf "$pkgdir/usr/lib/systemd/system/mosaicod.service.d/10-sandbox.conf"
    install -Dm644 mosaico-sandbox.conf "$pkgdir/usr/lib/systemd/system/mosaico-cleanup.service.d/10-sandbox.conf"
    install -Dm644 mosaico-sandbox.conf "$pkgdir/usr/lib/systemd/system/mosaico-store-optimizer.service.d/10-sandbox.conf"
    # TODO: Ship a man page once the mosaico repo provides one
    install -Dm644 "$pkgbase/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}

package_python-mosaicolabs() {
    pkgdesc='Python SDK for the Mosaico data platform'
    arch=(any)
    depends=(
        python
        python-av
        python-click
        python-mcap
        python-numpy
        python-pandas
        python-pillow
        python-protobuf
        python-pyarrow
        python-pydantic
        python-rich
        python-rosbags
        python-typer
        python-typing_extensions
    )
    optdepends=(
        'python-mcap-protobuf-support: MCAP bridge and its examples'
        'python-mujoco: MuJoCo visualization example'
        'python-pyulog: ULog bridge'
        'python-scikit-learn: scikit-learn base classes in mosaicolabs.ml'
    )

    python -m installer --destdir="$pkgdir" "$pkgbase"/mosaico-sdk-py/dist/*.whl
    install -Dm644 "$pkgbase/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}

package_mosaico() {
    pkgdesc="The data platform for robotics and physical AI (meta package)"
    depends=(mosaicod python-mosaicolabs)
    arch=(any)
}
