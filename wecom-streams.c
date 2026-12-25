// WeCom's drive attaches its data to a file as NTFS streams, "name:com.tencent.wedrive.size" and so on. Wine has no streams and
// makes ordinary files of them, eight per download. Give them a leading dot, so that file managers and Windows programs
// treat them as hidden. Files that an earlier version left behind get the dot when they are next used.
// Linked into the shim, which is preloaded into Wine's processes and wineserver.
#define _GNU_SOURCE
#undef _FORTIFY_SOURCE  // it would turn open and realpath into inline functions
#include <dlfcn.h>
#include <fcntl.h>
#include <limits.h>
#include <stdarg.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/stat.h>
#include <unistd.h>

static const char *hide(int dir, const char *path, char *buf)
{
    const char *stream = path ? strstr(path, ":com.tencent.wedrive.") : NULL, *name;
    if (!stream || strchr(stream, '/')) return path;
    name = memrchr(path, '/', stream - path);
    name = name ? name + 1 : path;
    if (*name == '.' || strlen(name) >= NAME_MAX || strlen(path) + 2 > PATH_MAX) return path;
    sprintf(buf, "%.*s.%s", (int)(name - path), path, name);
    if (faccessat(dir, buf, F_OK, 0) && !faccessat(dir, path, F_OK, 0)) renameat(dir, path, dir, buf);
    return buf;
}

#define NEXT(name) static __typeof__(&name) next; if (!next) next = (__typeof__(next))dlsym(RTLD_NEXT, #name)
#define HIDE(dir, path) char buf[PATH_MAX]; path = hide(dir, path, buf)

int open(const char *path, int flags, ...)
{
    NEXT(open); HIDE(AT_FDCWD, path);
    va_list args; va_start(args, flags); mode_t mode = va_arg(args, mode_t); va_end(args);
    return next(path, flags, mode);
}

int openat(int dir, const char *path, int flags, ...)
{
    NEXT(openat); HIDE(dir, path);
    va_list args; va_start(args, flags); mode_t mode = va_arg(args, mode_t); va_end(args);
    return next(dir, path, flags, mode);
}

int stat(const char *path, struct stat *st) { NEXT(stat); HIDE(AT_FDCWD, path); return next(path, st); }
int lstat(const char *path, struct stat *st) { NEXT(lstat); HIDE(AT_FDCWD, path); return next(path, st); }
int fstatat(int dir, const char *path, struct stat *st, int flags) { NEXT(fstatat); HIDE(dir, path); return next(dir, path, st, flags); }
int access(const char *path, int mode) { NEXT(access); HIDE(AT_FDCWD, path); return next(path, mode); }
int unlink(const char *path) { NEXT(unlink); HIDE(AT_FDCWD, path); return next(path); }
char *realpath(const char *path, char *out) { NEXT(realpath); HIDE(AT_FDCWD, path); return next(path, out); }
