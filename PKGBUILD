# Maintainer: William Varmus <0@willvar.tw>

pkgname=ossfs2-bin
pkgver=2.0.11
pkgrel=1
pkgdesc='High-performance FUSE client to mount Alibaba Cloud OSS buckets'
arch=('x86_64')
url='https://www.alibabacloud.com/help/en/oss/developer-reference/ossfs-2-0/'
# The prebuilt RPM declares "Commercial" and includes no separate license text.
license=('LicenseRef-Alibaba-OSSFS2-Commercial' 'LGPL-2.1-only')
# fuse3 supplies fusermount3; its current libfuse ABI cannot replace this RPM's library.
depends=('fuse3' 'ca-certificates')
provides=('ossfs2')
options=('!strip' '!debug')
_rpm="${pkgname}-${pkgver}-linux-${CARCH}.rpm"
_libfuse_license="${pkgname}-libfuse-LICENSE"
source=(
  "${_rpm}::https://gosspublic.alicdn.com/ossfs/ossfs2_${pkgver}_linux_${CARCH}.rpm"
  "${_libfuse_license}::https://raw.githubusercontent.com/aliyun/ossfs/978145badd48607bf93914218231c02f9f66e4f8/dependencies/pre-built/libfuse/LICENSE"
)
noextract=("${_rpm}")
sha256sums=('f22de2955a1e7c092d2a6f2315b57e6b6dd073b200d24b09475919efbc359246'
            'dc626520dcd53a22f727af3ee42c770e56c97a64fe3adb063799d8ab032fe551')

prepare() {
  cd "${srcdir}"
  bsdtar -xf "${_rpm}" \
    ./usr/local/bin/ossfs2 ./usr/local/lib64/ossfs2/libfuse3.so.3
}

package() {
  # The vendor ELF searches $ORIGIN first. Keep both files unmodified and private.
  install -Dm755 "${srcdir}/usr/local/bin/ossfs2" \
    "${pkgdir}/usr/lib/ossfs2/ossfs2"
  install -Dm644 "${srcdir}/usr/local/lib64/ossfs2/libfuse3.so.3" \
    "${pkgdir}/usr/lib/ossfs2/libfuse3.so.3"
  install -dm755 "${pkgdir}/usr/bin"
  ln -s ../lib/ossfs2/ossfs2 "${pkgdir}/usr/bin/ossfs2"
  ln -s ossfs2 "${pkgdir}/usr/bin/mount.ossfs2"
  install -Dm644 "${srcdir}/${_libfuse_license}" \
    "${pkgdir}/usr/share/licenses/${pkgname}/libfuse-LICENSE"
  install -Dm644 /dev/stdin "${pkgdir}/usr/share/licenses/${pkgname}/OSSFS2-NOTICE" <<'EOF'
The executable is the original file from the official Alibaba Cloud RPM.
The RPM declares "Commercial" but does not include separate license text
for the executable. This notice is not a license grant.

Official download and installation documentation:
https://www.alibabacloud.com/help/en/oss/developer-reference/ossfs-2-0/
Source for the separately licensed libfuse 3.16.2 library:
https://github.com/libfuse/libfuse/releases/tag/fuse-3.16.2
EOF
}
