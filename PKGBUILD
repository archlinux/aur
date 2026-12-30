# Maintainer: AlphaLynx <alphalynx at alphalynx dot dev>

pkgname=lzbench-bin
_name=${pkgname%-bin}
pkgver=2.5
pkgrel=1
pkgdesc='An in-memory benchmark of open-source compressors'
arch=(aarch64 powerpc64le x86_64)
url=https://github.com/inikep/$_name
license=(
    '0BSD'                                          # toybox (bundled in indexed_bzip2), xz
    'AGPL-3.0-only'                                 # fluid
    'Apache-2.0'                                    # glza, kanzi-cpp, libbsc, libsais (bundled in bzip3), tamp, ultrazip, yappy
    'Apache-2.0 WITH LLVM-exception'                # libsais (bundled in indexed_bzip2, libbsc)
    'BSD-2-Clause'                                  # kitten-red, lizard, lz4, lzlib, lzsse, wlz4, wzip, xxhash (bundled in aceapex, lz4, openzl)
    'BSD-2-Clause OR GPL-2.0-or-later'              # lzf
    'BSD-3-Clause'                                  # gipfeli, lzfse, openzl, snappy, zling, zstd code in mzstd, wlz4 and wzip, zxc
    'BSD-3-Clause OR GPL-2.0-only'                  # fast-lzma2, fse and huf (bundled in lizard, openzl), zstd
    'bzip2-1.0.6'                                   # bzip2
    'CC0-1.0'                                       # wflz
    'CDDL-1.0'                                      # lzjb
    'GPL-1.0-only OR GPL-2.0-only OR GPL-3.0-only'  # quicklz
    'GPL-2.0-only OR GPL-3.0-only'                  # lzbench
    'GPL-2.0-or-later'                              # lzmat, lzo, ucl
    'GPL-3.0-or-later'                              # lbzip2, pulsar, tornado
    'GPL-3.0-or-later WITH GCC-exception-3.1'       # libgcc, libgomp, libstdc++ (statically linked)
    'LGPL-2.1-or-later'                             # glibc (statically linked)
    'LGPL-3.0-or-later'                             # bzip3
    'LicenseRef-Public-Domain'                      # 7-zip, crush, lzham, lzrw, ppmd8
    'MIT'                                           # aceapex, borrowed-buf, branches, brotli, fastlz, go-brrr, krapfli, libdeflate, libdivsufsort (bundled in zstd), lzav, memlz, misa77, rapidhash (bundled in zxc), skim, slz
    'MIT OR Apache-2.0'                             # density, fearless_simd, indexed_bzip2, mbrotli, mzstd, thiserror, zmash
    'MIT OR Apache-2.0 WITH LLVM-exception'         # ARM Optimized Routines (bundled in go-brrr)
    'MIT AND Unlicense'                             # zpaq
    'Unlicense'                                     # csc, yalz77
    'Zlib'                                          # brieflz, liblzg, pdqsort (bundled in openzl), zlib, zlib-ng, zlib-turbo
)
provides=($_name)
conflicts=($_name)
source=($url/archive/v$pkgver/$_name-$pkgver.tar.gz
        $_name-$pkgver-aceapex-LICENSE::https://raw.githubusercontent.com/yasha1971-coder/aceapex/v2.6.6/LICENSE
        $_name-$pkgver-fastlz-LICENSE::https://raw.githubusercontent.com/ariya/FastLZ/0.5.0/LICENSE.MIT
        $_name-$pkgver-gcc-RUNTIME.LIBRARY.EXCEPTION::https://raw.githubusercontent.com/gcc-mirror/gcc/releases/gcc-15.2.0/COPYING.RUNTIME
        $_name-$pkgver-liblzg-LICENSE::https://gitlab.com/mbitsnbites/liblzg/-/raw/182b56cb36843720f38eff2ec30db1deac4e85bd/LICENSE.txt
        $_name-$pkgver-memlz-LICENSE::https://raw.githubusercontent.com/rrrlasse/memlz/5fe7ccd56d04231a1e0f44ad108fc6b6e6b9c158/LICENSE
        $_name-$pkgver-optimized-routines-LICENSE::https://raw.githubusercontent.com/ARM-software/optimized-routines/v26.01/LICENSE
        $_name-$pkgver-xxhash-LICENSE::https://raw.githubusercontent.com/Cyan4973/xxHash/v0.8.3/LICENSE
        $_name-$pkgver-zxc-LICENSE::https://raw.githubusercontent.com/hellobertrand/zxc/v1.1.0/LICENSE
        $_name-$pkgver-zxc-THIRD_PARTY_NOTICES::https://raw.githubusercontent.com/hellobertrand/zxc/v1.1.0/THIRD_PARTY_NOTICES)
source_aarch64=($_name-$pkgver-aarch64.gz::$url/releases/download/v$pkgver/lzbench${pkgver//.}_aarch64-linux-gnu-gcc13.gz)
source_powerpc64le=($_name-$pkgver-powerpc64le.gz::$url/releases/download/v$pkgver/lzbench${pkgver//.}_powerpc64le-linux-gnu-gcc13.gz)
source_x86_64=($_name-$pkgver-x86_64.gz::$url/releases/download/v$pkgver/lzbench${pkgver//.}_x86_64-linux-gnu-gcc15.gz)
b2sums=('70d0362a82d5c72f920ea7169d04f08d4dc484ba9d07b176af7da05691fea564e355fed455fda52894141f6390f1b24425ddeb480578f187241317cfec6e3ca3'
        '9e913ac7811083c8033ecb692f90d9f0b6fd0ae3b31f0111add05758d6d27362de9002754f968bdeabd659f2764a8b9e5c45cce197a2488db5947b3b14f2a65e'
        '4aef9b1eaff06cb7af4afe4be4815014f90bf8658441c37b21f9216673f54a356e7f4924e79f84cf76bd696536bee564fe1e9548e8336cca1e9d5c51cb43d2db'
        '406f42ba63adca014628e3e605d6dc2aa445c73e61c91530a1500082e9a1919a90fb21932c05613c865e534e26f466515e8f290b29a80a5325856908556602c3'
        'b5c06bea9633a9e84116d64e21a3ee93e9294a6174a3917acf570a1ddbde6ce89229e61663189a0ba8e31bc8293a9050189d645d229a55533392dff8bbcb27a5'
        '0d1d139c217eda4a7f35beb32364bbf6c6d4b8bc23e83f7444c75c2f89a29a0835485e507786875f4a4c896989dc87a9e1a01bc38b5ad693c260323d009b8826'
        '91e7444e7f55f9ea39c89331ed6c090836f56826e14005ee7d76b6d183acc70c9d0335c90d93f49be3ee8f7965e6a7ad679556e3daabad8e576979abc8f6789c'
        '55f75e0aa3d672e43562c1adf514f18ba145528d137c9848021d5f1a631d448e2e7d7102d892ce192c87050c926fe6bf2d85c2b75ab0ea08fba05a38d3b1b2c6'
        '519f15e022423a32098bc6bb8be611b34f847d5460027ee264a959182ef1d208922c33bd4aeb7e966c7c356eb30f9c77b59c98ae3677eceb7eba9f5ed7586b97'
        'b5567d4898e21b7b2b639e0631f0054bb7ea6d6a517f1796705d034301e0f59448ff14609cfd6fb89a120e02675370e01f4667bd9c216d1994f10dcfda393e52')
b2sums_aarch64=('4a15cffa87043eaf7eab3b861caccac33b064cf9a2b60b647a6c7d58e5aa6b43598296381ad0beacd59b4bd9f9f514cf2d067368ab70e67e559cae99b87d8af4')
b2sums_powerpc64le=('83503827fc124d4e73290af279ddf900990d3aefe5c883aeb18fb68da9d31262134197ebf4a2b15d38e43c9cf1452078b3672c7a95d24bb7cff91d1485e51505')
b2sums_x86_64=('b3b2f6c197a712f4d3592856afee532618f6232c483c272e9561b2869f560d2020e0a5eb42906bc63e1a797728dfbf20bc3298d339e38bd48cb1733efb5be15c')

package() {
    install -Dm755 $_name-$pkgver-$CARCH "$pkgdir/usr/bin/lzbench"

    cd $_name-$pkgver
    install -Dm644 doc/lzbench.7.txt "$pkgdir/usr/share/man/man7/lzbench.7"

    local license_dir="$pkgdir/usr/share/licenses/$pkgname"
    install -Dm644 bwt/bzip2/LICENSE                                 "$license_dir/bzip2-LICENSE"
    install -Dm644 bwt/libbsc/libbsc/bwt/libsais/LICENSE             "$license_dir/libsais-LICENSE"
    install -Dm644 bwt/librapidarchive/LICENSE-MIT                   "$license_dir/indexed_bzip2-LICENSE"
    install -Dm644 lz+entropy/brotli/LICENSE                         "$license_dir/brotli-LICENSE"
    install -Dm644 lz+entropy/fast-lzma2/LICENSE                     "$license_dir/fast-lzma2-LICENSE"
    install -Dm644 lz+entropy/gipfeli/COPYING                        "$license_dir/gipfeli-COPYING"
    install -Dm644 lz+entropy/gobrrr/LICENSE                         "$license_dir/go-brrr-LICENSE"
    install -Dm644 lz+entropy/krapfli/LICENSE                        "$license_dir/krapfli-LICENSE"
    install -Dm644 lz+entropy/krapfli/THIRD_PARTY_NOTICES.md         "$license_dir/krapfli-THIRD_PARTY_NOTICES.md"
    install -Dm644 lz+entropy/libdeflate/COPYING                     "$license_dir/libdeflate-COPYING"
    install -Dm644 lz+entropy/lizard/LICENSE                         "$license_dir/lizard-LICENSE"
    install -Dm644 lz+entropy/lzfse/LICENSE                          "$license_dir/lzfse-LICENSE"
    install -Dm644 lz+entropy/lzham/LICENSE                          "$license_dir/lzham-LICENSE"
    install -Dm644 lz+entropy/lzlib/COPYING                          "$license_dir/lzlib-COPYING"
    install -Dm644 lz+entropy/mbrotli/LICENSE-MIT                    "$license_dir/mbrotli-LICENSE"
    install -Dm644 lz+entropy/mbrotli/NOTICE                         "$license_dir/mbrotli-NOTICE"
    install -Dm644 lz+entropy/misa77/LICENSE                         "$license_dir/misa77-LICENSE"
    install -Dm644 lz+entropy/mzstd/LICENSE-MIT                      "$license_dir/mzstd-LICENSE"
    install -Dm644 lz+entropy/mzstd/NOTICE                           "$license_dir/mzstd-NOTICE"
    install -Dm644 lz+entropy/slz/LICENSE                            "$license_dir/slz-LICENSE"
    install -Dm644 lz+entropy/ultrazip/NOTICE                        "$license_dir/ultrazip-NOTICE"
    install -Dm644 lz+entropy/wzip/LICENSE                           "$license_dir/wzip-LICENSE"
    install -Dm644 lz+entropy/wzip/NOTICE                            "$license_dir/wzip-NOTICE"
    install -Dm644 lz+entropy/xz/COPYING                             "$license_dir/xz-COPYING"
    install -Dm644 lz+entropy/xz/COPYING.0BSD                        "$license_dir/xz-COPYING.0BSD"
    install -Dm644 lz+entropy/zlib/LICENSE                           "$license_dir/zlib-LICENSE"
    install -Dm644 lz+entropy/zlib-ng/LICENSE.md                     "$license_dir/zlib-ng-LICENSE.md"
    install -Dm644 lz+entropy/zlib-turbo/LICENSE                     "$license_dir/zlib-turbo-LICENSE"
    install -Dm644 lz+entropy/zlib-turbo/NOTICE                      "$license_dir/zlib-turbo-NOTICE"
    install -Dm644 lz+entropy/zmash/LICENSE-MIT                      "$license_dir/zmash-LICENSE"
    install -Dm644 lz+entropy/zstd/LICENSE                           "$license_dir/zstd-LICENSE"
    install -Dm644 lz/brieflz/LICENSE                                "$license_dir/brieflz-LICENSE"
    install -Dm644 lz/kitten-red/LICENSE                             "$license_dir/kitten-red-LICENSE"
    install -Dm644 lz/lz4/lib/LICENSE                                "$license_dir/lz4-LICENSE"
    install -Dm644 lz/lzav/LICENSE                                   "$license_dir/lzav-LICENSE"
    install -Dm644 lz/lzsse/LICENSE                                  "$license_dir/lzsse-LICENSE"
    install -Dm644 lz/snappy/COPYING                                 "$license_dir/snappy-COPYING"
    install -Dm644 lz/wlz4/LICENSE                                   "$license_dir/wlz4-LICENSE"
    install -Dm644 lz/wlz4/NOTICE                                    "$license_dir/wlz4-NOTICE"
    install -Dm644 misc/density/src/LICENSE-MIT                      "$license_dir/density-LICENSE"
    install -Dm644 misc/openzl/LICENSE                               "$license_dir/openzl-LICENSE"
    install -Dm644 misc/rust-codecs/vendor/borrowed-buf/LICENSE      "$license_dir/borrowed-buf-LICENSE"
    install -Dm644 misc/rust-codecs/vendor/branches/LICENSE          "$license_dir/branches-LICENSE"
    install -Dm644 misc/rust-codecs/vendor/fearless_simd/LICENSE-MIT "$license_dir/fearless_simd-LICENSE"
    install -Dm644 misc/rust-codecs/vendor/thiserror/LICENSE-MIT     "$license_dir/thiserror-LICENSE"
    install -Dm644 misc/skim/LICENSE                                 "$license_dir/skim-LICENSE"
    install -Dm644 misc/zpaq/COPYING                                 "$license_dir/zpaq-COPYING"

    # Licenses absent in the lzbench tarball
    install -Dm644 "$srcdir/$_name-$pkgver-aceapex-LICENSE"               "$license_dir/aceapex-LICENSE"
    install -Dm644 "$srcdir/$_name-$pkgver-fastlz-LICENSE"                "$license_dir/fastlz-LICENSE"
    install -Dm644 "$srcdir/$_name-$pkgver-gcc-RUNTIME.LIBRARY.EXCEPTION" "$license_dir/gcc-RUNTIME.LIBRARY.EXCEPTION"
    install -Dm644 "$srcdir/$_name-$pkgver-liblzg-LICENSE"                "$license_dir/liblzg-LICENSE"
    install -Dm644 "$srcdir/$_name-$pkgver-memlz-LICENSE"                 "$license_dir/memlz-LICENSE"
    install -Dm644 "$srcdir/$_name-$pkgver-optimized-routines-LICENSE"    "$license_dir/optimized-routines-LICENSE"
    install -Dm644 "$srcdir/$_name-$pkgver-xxhash-LICENSE"                "$license_dir/xxhash-LICENSE"
    install -Dm644 "$srcdir/$_name-$pkgver-zxc-LICENSE"                   "$license_dir/zxc-LICENSE"
    install -Dm644 "$srcdir/$_name-$pkgver-zxc-THIRD_PARTY_NOTICES"       "$license_dir/zxc-THIRD_PARTY_NOTICES"

    # License files not provided or only in source code
    cat > "$license_dir/libzling-LICENSE" <<'EOF'
Copyright (C) 2012-2013 by Zhang Li <zhangli10 at baidu.com>
All rights reserved.

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions
are met:
1. Redistributions of source code must retain the above copyright
   notice, this list of conditions and the following disclaimer.
2. Redistributions in binary form must reproduce the above copyright
   notice, this list of conditions and the following disclaimer in the
   documentation and/or other materials provided with the distribution.
3. Neither the name of the project nor the names of its contributors
   may be used to endorse or promote products derived from this software
   without specific prior written permission.

THIS SOFTWARE IS PROVIDED BY THE PROJECT AND CONTRIBUTORS ``AS IS'' AND
ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE
IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE
ARE DISCLAIMED.  IN NO EVENT SHALL THE PROJECT OR CONTRIBUTORS BE LIABLE
FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL
DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS
OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION)
HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT
LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY
OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF
SUCH DAMAGE.
EOF

    cat > "$license_dir/lzf-LICENSE" <<'EOF'
Copyright (c) 2000-2010 Marc Alexander Lehmann <schmorp@schmorp.de>

Redistribution and use in source and binary forms, with or without modifica-
tion, are permitted provided that the following conditions are met:

  1.  Redistributions of source code must retain the above copyright notice,
      this list of conditions and the following disclaimer.

  2.  Redistributions in binary form must reproduce the above copyright
      notice, this list of conditions and the following disclaimer in the
      documentation and/or other materials provided with the distribution.

THIS SOFTWARE IS PROVIDED BY THE AUTHOR ``AS IS'' AND ANY EXPRESS OR IMPLIED
WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MER-
CHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED.  IN NO
EVENT SHALL THE AUTHOR BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPE-
CIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO,
PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS;
OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY,
WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTH-
ERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED
OF THE POSSIBILITY OF SUCH DAMAGE.

Alternatively, the contents of this file may be used under the terms of
the GNU General Public License ("GPL") version 2 or any later version,
in which case the provisions of the GPL are applicable instead of
the above. If you wish to allow the use of your version of this file
only under the terms of the GPL and not to allow others to use your
version of this file under the BSD license, indicate your decision
by deleting the provisions above and replace them with the notice
and other provisions required by the GPL. If you do not delete the
provisions above, a recipient may use your version of this file under
either the BSD or the GPL.
EOF

    cat > "$license_dir/lzsse-platform-LICENSE" <<'EOF'
Copyright (c) 2016, Brian Marshall
All rights reserved.

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are met:

1. Redistributions of source code must retain the above copyright notice, this
list of conditions and the following disclaimer.
2. Redistributions in binary form must reproduce the above copyright notice,
this list of conditions and the following disclaimer in the documentation
and/or other materials provided with the distribution.

THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS "AS IS" AND
ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED
WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE
DISCLAIMED. IN NO EVENT SHALL THE COPYRIGHT OWNER OR CONTRIBUTORS BE LIABLE FOR
ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES
(INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES;
LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND
ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT
(INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS
SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.
EOF

    cat > "$license_dir/pdqsort-LICENSE" <<'EOF'
Copyright (c) 2021 Orson Peters

This software is provided 'as-is', without any express or implied warranty.
In no event will the authors be held liable for any damages arising from the
use of this software.

Permission is granted to anyone to use this software for any purpose,
including commercial applications, and to alter it and redistribute it
freely, subject to the following restrictions:

1. The origin of this software must not be misrepresented; you must not
   claim that you wrote the original software. If you use this software in a
   product, an acknowledgment in the product documentation would be appreciated
   but is not required.

2. Altered source versions must be plainly marked as such, and must not be
   misrepresented as being the original software.

3. This notice may not be removed or altered from any source distribution.
EOF

    cat > "$license_dir/uslz-LICENSE" <<'EOF'
Copyright (C) 2026 HAProxy Technologies

Permission is hereby granted, free of charge, to any person obtaining
a copy of this software and associated documentation files (the
"Software"), to deal in the Software without restriction, including
without limitation the rights to use, copy, modify, merge, publish,
distribute, sublicense, and/or sell copies of the Software, and to
permit persons to whom the Software is furnished to do so, subject to
the following conditions:

The above copyright notice and this permission notice shall be
included in all copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND,
EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES
OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND
NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT
HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY,
WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING
FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR
OTHER DEALINGS IN THE SOFTWARE.
EOF
}
