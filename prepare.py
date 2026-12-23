#!/usr/bin/env python3
"""Prepare a fresh patched source tree. Never installs or loads a driver."""
import argparse, gzip, hashlib, pathlib, shutil, struct, subprocess, tempfile

HERE = pathlib.Path(__file__).resolve().parent
SHA256 = '04c286ba452fe0cfbea2c47465f0c48b0659c09b896f05f363feba680dd8efda'

# Exact R_X86_64_PLT32 call sites in musa 3.1.0 mtgpu_core.o_binary (pinned by SHA256 above).
# Redirects only those 5 relocations to C wrappers in src/pvr/osfunc.c without altering .text bytes.
DMABUF_RELOC_REDIRECTS = {
    0x6552e: ('PhysmemGetDmaBuf', 'mtgpu_s30_physmem_get_dmabuf'),
    0xf0bdf: ('PMRSetDmaBuf', 'mtgpu_s30_pmr_set_dmabuf_exported'),
    0x12304e: ('mtgpu_buffer_sync_create_syncobj', 'mtgpu_s30_buffer_sync_create_syncobj'),
    0x15a10d: ('mtgpu_buffer_sync_create_syncobj', 'mtgpu_s30_buffer_sync_create_syncobj'),
    0x15b81d: ('mtgpu_buffer_sync_create_syncobj', 'mtgpu_s30_buffer_sync_create_syncobj'),
}


def _cstr(blob: bytes, offset: int) -> str:
    end = blob.index(b'\x00', offset)
    return blob[offset:end].decode('ascii')


def retarget_dmabuf_relocs(obj_path: pathlib.Path) -> None:
    buf = bytearray(obj_path.read_bytes())
    if len(buf) < 64 or buf[:6] != b'\x7fELF\x02\x01':
        raise ValueError(f'{obj_path}: not a 64-bit little-endian ELF object')

    e_type, e_machine, _, _, _, e_shoff, _, _, _, _, e_shentsize, e_shnum, e_shstrndx = struct.unpack_from(
        '<HHIQQQIHHHHHH', buf, 16
    )
    if e_type != 1 or e_machine != 62 or e_shentsize != 64:
        raise ValueError(f'{obj_path}: unexpected ELF header (type={e_type}, machine={e_machine})')
    if e_shstrndx >= e_shnum:
        raise ValueError(f'{obj_path}: invalid e_shstrndx {e_shstrndx}')

    shdrs = [list(struct.unpack_from('<IIQQQQIIQQ', buf, e_shoff + i * 64)) for i in range(e_shnum)]
    shstr_off, shstr_size = shdrs[e_shstrndx][4], shdrs[e_shstrndx][5]
    shstr = bytes(buf[shstr_off:shstr_off + shstr_size])
    by_name = {_cstr(shstr, s[0]): (i, s) for i, s in enumerate(shdrs)}

    sym_idx, sym_shdr = by_name['.symtab']
    str_idx, str_shdr = by_name['.strtab']
    _, rela_shdr = by_name['.rela.text']
    if sym_shdr[1] != 2 or str_shdr[1] != 3 or rela_shdr[1] != 4:
        raise ValueError(f'{obj_path}: unexpected section types')
    if sym_shdr[6] != str_idx or sym_shdr[9] != 24 or rela_shdr[9] != 24:
        raise ValueError(f'{obj_path}: unexpected symtab/rela metadata')

    strtab = bytearray(buf[str_shdr[4]:str_shdr[4] + str_shdr[5]])
    symtab = bytearray(buf[sym_shdr[4]:sym_shdr[4] + sym_shdr[5]])
    num_syms = len(symtab) // 24

    def sym_name(idx: int) -> str:
        st_name = struct.unpack_from('<I', symtab, idx * 24)[0]
        return _cstr(strtab, st_name)

    new_sym_indices = {}
    for _, new_name in DMABUF_RELOC_REDIRECTS.values():
        if new_name in new_sym_indices:
            continue
        for i in range(num_syms):
            if sym_name(i) == new_name:
                raise ValueError(f'{obj_path}: wrapper symbol {new_name} already exists')
        name_off = len(strtab)
        strtab.extend(new_name.encode('ascii') + b'\x00')
        # STB_GLOBAL (1) << 4 | STT_NOTYPE (0), SHN_UNDEF (0)
        symtab.extend(struct.pack('<IBBHQQ', name_off, 0x10, 0, 0, 0, 0))
        new_sym_indices[new_name] = num_syms
        num_syms += 1

    rela_off, rela_size = rela_shdr[4], rela_shdr[5]
    matched = set()
    for pos in range(rela_off, rela_off + rela_size, 24):
        r_offset, r_info, r_addend = struct.unpack_from('<QQq', buf, pos)
        if r_offset not in DMABUF_RELOC_REDIRECTS:
            continue
        old_idx = r_info >> 32
        r_type = r_info & 0xffffffff
        exp_old, new_name = DMABUF_RELOC_REDIRECTS[r_offset]
        actual_old = sym_name(old_idx)
        if actual_old != exp_old or r_type != 4 or r_addend != -4:
            raise ValueError(
                f'{obj_path}: reloc 0x{r_offset:x} mismatch '
                f'(sym={actual_old}, type={r_type}, addend={r_addend})'
            )
        new_r_info = (new_sym_indices[new_name] << 32) | r_type
        struct.pack_into('<Q', buf, pos + 8, new_r_info)
        matched.add(r_offset)

    missing = set(DMABUF_RELOC_REDIRECTS) - matched
    if missing:
        raise ValueError(f'{obj_path}: missing relocations {[hex(x) for x in sorted(missing)]}')

    new_str_off = len(buf)
    buf.extend(strtab)
    pad = (-len(buf)) & 7
    if pad:
        buf.extend(b'\x00' * pad)
    new_sym_off = len(buf)
    buf.extend(symtab)

    str_shdr[4], str_shdr[5] = new_str_off, len(strtab)
    sym_shdr[4], sym_shdr[5] = new_sym_off, len(symtab)
    struct.pack_into('<IIQQQQIIQQ', buf, e_shoff + str_idx * 64, *str_shdr)
    struct.pack_into('<IIQQQQIIQQ', buf, e_shoff + sym_idx * 64, *sym_shdr)

    obj_path.write_bytes(buf)


p = argparse.ArgumentParser()
p.add_argument('--deb', type=pathlib.Path, required=True)
p.add_argument('--output', type=pathlib.Path, required=True)
a = p.parse_args()
a.deb = a.deb.resolve()
a.output = a.output.resolve()
if a.output.exists():
    p.error('output must not exist; existing work is never replaced')
if hashlib.sha256(a.deb.read_bytes()).hexdigest() != SHA256:
    p.error('vendor archive checksum does not match the reviewed 3.1.0 package')
with tempfile.TemporaryDirectory(prefix='mtgpu-prepare-') as d:
    d = pathlib.Path(d)
    # Known-hash vendor archive, extract kernel sources only.
    with (d / 'data.tar.xz').open('wb') as out:
        subprocess.run(['bsdtar', '-xOf', str(a.deb), 'data.tar.xz'], stdout=out, check=True)
    subprocess.run(['bsdtar', '-xf', str(d / 'data.tar.xz'), '-C', str(d), './usr/src/mtgpu-3.1.0'], check=True)
    source = d / 'usr/src/mtgpu-3.1.0'
    c = source / 'conftest'
    c.write_bytes(gzip.decompress(c.read_bytes().split(b'\n', 48)[48]))
    subprocess.run(['patch', '--batch', '--fuzz=0', '-p1', '-i', str(HERE / 'patches/linux-modern.patch')], cwd=source, check=True, stdout=subprocess.DEVNULL)
    retarget_dmabuf_relocs(source / 'objs/x86_64/mtgpu_core.o_binary')
    a.output.parent.mkdir(parents=True, exist_ok=True)
    shutil.copytree(source, a.output, symlinks=True)
print(a.output)
