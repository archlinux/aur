/*
 * Workaround for upstream Tencent QQ Linux startup crash:
 *   "*** buffer overflow detected ***: terminated" (SIGABRT)
 *
 * Root cause:
 *   1. Chromium's SetProcessTitleFromCommandLine() overwrites argv[0] in place
 *      with "<exe_path> <arg1> <arg2> ...".
 *   2. QQ's launcher subsequently calls dladdr() on an address in the main
 *      executable and copies info.dli_fname into a fixed 256-byte stack buffer
 *      via strcpy() (__strcpy_chk).
 *   3. In glibc, dladdr() returns _dl_argv[0] as dli_fname for the main binary,
 *      so any command line >= 256 bytes triggers _FORTIFY_SOURCE abort (and any
 *      flag containing '/' can also confuse QQ's reverse-'/' directory lookup).
 *
 * This shim intercepts dladdr() and restores info->dli_fname to the real
 * /proc/self/exe path whenever it detects that dli_fname has been overwritten
 * with "<exe_path> <args...>".
 */

#define _GNU_SOURCE
#include <dlfcn.h>
#include <limits.h>
#include <pthread.h>
#include <string.h>
#include <unistd.h>

#ifndef PATH_MAX
#define PATH_MAX 4096
#endif

typedef int (*dladdr_fn)(const void *, Dl_info *);

static pthread_once_t init_once = PTHREAD_ONCE_INIT;
static dladdr_fn real_dladdr = NULL;
static char exe_path[PATH_MAX];
static size_t exe_len = 0;

static void init_shim(void) {
    void *sym = dlsym(RTLD_NEXT, "dladdr");
    memcpy(&real_dladdr, &sym, sizeof(real_dladdr));

    ssize_t len = readlink("/proc/self/exe", exe_path, sizeof(exe_path) - 1);
    if (len > 0) {
        exe_path[len] = '\0';
        static const char deleted_suffix[] = " (deleted)";
        const size_t suffix_len = sizeof(deleted_suffix) - 1;
        if ((size_t)len > suffix_len &&
            strcmp(exe_path + len - suffix_len, deleted_suffix) == 0) {
            len -= (ssize_t)suffix_len;
            exe_path[len] = '\0';
        }
        exe_len = (size_t)len;
    }
}

__attribute__((visibility("default")))
int dladdr(const void *addr, Dl_info *info) {
    pthread_once(&init_once, init_shim);
    if (!real_dladdr) {
        return 0;
    }

    int ret = real_dladdr(addr, info);
    if (ret != 0 && info->dli_fname != NULL && exe_len > 0) {
        if (strncmp(info->dli_fname, exe_path, exe_len) == 0 &&
            info->dli_fname[exe_len] == ' ') {
            info->dli_fname = exe_path;
        }
    }
    return ret;
}
