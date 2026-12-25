// wecom-share shim: LD_PRELOADed into Wine. Reads of the X root window are black under
// rootless Xwayland, so serve them from the frames that wecom-share-helper publishes.
// Layout of the shared file must match Header/Stream in wecom-share-helper.
#define _GNU_SOURCE
#include <X11/Xlib.h>
#include <X11/Xutil.h>
#include <X11/extensions/shape.h>
#include <dlfcn.h>
#include <fcntl.h>
#include <pthread.h>
#include <signal.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/mman.h>
#include <sys/stat.h>
#include <time.h>
#include <unistd.h>

#define MAGIC 0x57435332u
#define MAX_STREAMS 8
enum { IDLE, STARTING, STREAMING, DENIED };

struct stream { int32_t x, y, w, h; uint32_t front, pad; uint64_t off[2]; };
struct header {
    uint32_t magic, helper_pid, state, nstreams;
    uint64_t request_ns;
    int32_t cursor_x, cursor_y, cursor_valid, pad;
    struct stream s[MAX_STREAMS];
};

static struct header *shm;
static size_t shm_size;
static int in_wine;
static pthread_mutex_t lock = PTHREAD_MUTEX_INITIALIZER;

static uint64_t now_ns(void)
{
    struct timespec t;
    clock_gettime(CLOCK_MONOTONIC, &t);
    return t.tv_sec * 1000000000ull + t.tv_nsec;
}

__attribute__((constructor)) static void init(void)
{
    char exe[4096];
    ssize_t n = readlink("/proc/self/exe", exe, sizeof exe - 1);
    if (n > 0) { exe[n] = 0; in_wine = strstr(exe, "wine") != NULL; }
}

static struct header *get_shm(void)
{
    pthread_mutex_lock(&lock);
    if (!shm) {
        char path[4096];
        struct stat st;
        const char *dir = getenv("XDG_RUNTIME_DIR");
        snprintf(path, sizeof path, "%s/wecom-share.shm", dir ? dir : "/nonexistent");
        int fd = open(path, O_RDWR | O_CLOEXEC | O_NOFOLLOW);
        if (fd >= 0) {
            if (!fstat(fd, &st) && st.st_uid == getuid() && st.st_size > (off_t)sizeof *shm) {
                void *p = mmap(NULL, st.st_size, PROT_READ | PROT_WRITE, MAP_SHARED | MAP_NORESERVE, fd, 0);
                if (p != MAP_FAILED) { shm = p; shm_size = st.st_size; }
            }
            close(fd);
        }
    }
    pthread_mutex_unlock(&lock);
    return shm && shm->magic == MAGIC ? shm : NULL;
}

static uint32_t state_of(struct header *h) { return __atomic_load_n(&h->state, __ATOMIC_ACQUIRE); }

// Opt-in diagnostics: WECOM_SHARE_LOG=<file> records who reads the screen and whether it was served.
static int trace(const char *fn, unsigned w, unsigned h, int served)
{
    static int fd = -2;
    static unsigned n;
    if (fd == -2) {
        const char *p = getenv("WECOM_SHARE_LOG");
        fd = p && in_wine ? open(p, O_WRONLY | O_CREAT | O_APPEND | O_CLOEXEC, 0600) : -1;
    }
    if (fd >= 0 && (n++ < 40 || n % 100 == 0))
        dprintf(fd, "%.3f pid=%d %s %ux%u served=%d n=%u\n", now_ns() / 1e9, getpid(), fn, w, h, served, n);
    return served;
}

// Announce that somebody is reading the screen; true when frames are available.
static int frames_ready(unsigned w, unsigned h)
{
    static uint64_t waited_ns;
    struct header *s = in_wine ? get_shm() : NULL;
    if (!s || kill(s->helper_pid, 0)) return 0;
    uint64_t now = now_ns();
    // Tiny reads (colour pickers, hit tests) never open a capture session on their own.
    if (state_of(s) != STREAMING && (w < 320 || h < 200)) return 0;
    __atomic_store_n(&s->request_ns, now, __ATOMIC_RELEASE);
    // One-shot screenshots need the first frame, so wait for it, but not again on every
    // read while the user is still looking at the portal dialog.
    if (state_of(s) != STREAMING && now - waited_ns > 15000000000ull) {
        for (int i = 0; i < 200 && state_of(s) != STREAMING && state_of(s) != DENIED; i++) usleep(10000);
        waited_ns = now_ns();
    }
    return state_of(s) == STREAMING;
}

static XImage *make_image(Display *d, int x, int y, unsigned w, unsigned h)
{
    struct header *s = shm;
    char *data = calloc(h, (size_t)w * 4);
    if (!data) return NULL;
    int scr = DefaultScreen(d);
    XImage *img = XCreateImage(d, DefaultVisual(d, scr), DefaultDepth(d, scr), ZPixmap, 0, data, w, h, 32, w * 4);
    if (!img) { free(data); return NULL; }
    if (img->bits_per_pixel != 32) { XDestroyImage(img); return NULL; }
    uint32_t n = s->nstreams < MAX_STREAMS ? s->nstreams : MAX_STREAMS;
    for (uint32_t i = 0; i < n; i++) {
        struct stream st = s->s[i];
        uint64_t off = st.off[__atomic_load_n(&s->s[i].front, __ATOMIC_ACQUIRE) & 1];
        if (st.w <= 0 || st.h <= 0 || off + (uint64_t)st.w * st.h * 4 > shm_size) continue;
        int x0 = x > st.x ? x : st.x, y0 = y > st.y ? y : st.y;
        int x1 = x + (int)w < st.x + st.w ? x + (int)w : st.x + st.w;
        int y1 = y + (int)h < st.y + st.h ? y + (int)h : st.y + st.h;
        if (x0 >= x1) continue;
        for (int r = y0; r < y1; r++)
            memcpy(data + ((size_t)(r - y) * w + (x0 - x)) * 4,
                   (char *)s + off + ((size_t)(r - st.y) * st.w + (x0 - st.x)) * 4, (size_t)(x1 - x0) * 4);
    }
    return img;
}

XImage *XGetImage(Display *d, Drawable w, int x, int y, unsigned wd, unsigned h, unsigned long mask, int fmt)
{
    static __typeof__(&XGetImage) real;
    if (!real) real = (__typeof__(real))dlsym(RTLD_NEXT, "XGetImage");
    if (fmt == ZPixmap && w == DefaultRootWindow(d) && trace("XGetImage", wd, h, frames_ready(wd, h))) {
        XImage *img = make_image(d, x, y, wd, h);
        if (img) return img;
    }
    return real(d, w, x, y, wd, h, mask, fmt);
}

// Xwayland stops tracking the pointer while it is over a Wayland window, so the cursor WeCom draws
// into the share would freeze there. Report KWin's position instead while a capture is running.
Bool XQueryPointer(Display *d, Window w, Window *root, Window *child, int *rx, int *ry, int *wx, int *wy, unsigned *mask)
{
    static __typeof__(&XQueryPointer) real;
    if (!real) real = (__typeof__(real))dlsym(RTLD_NEXT, "XQueryPointer");
    Bool ret = real(d, w, root, child, rx, ry, wx, wy, mask);
    if (ret && in_wine && shm && *child == None && w == DefaultRootWindow(d) &&
        state_of(shm) == STREAMING && shm->cursor_valid && !kill(shm->helper_pid, 0)) {
        *rx = *wx = shm->cursor_x;
        *ry = *wy = shm->cursor_y;
    }
    return ret;
}

int XCopyArea(Display *d, Drawable src, Drawable dst, GC gc, int sx, int sy, unsigned w, unsigned h, int dx, int dy)
{
    static __typeof__(&XCopyArea) real;
    if (!real) real = (__typeof__(real))dlsym(RTLD_NEXT, "XCopyArea");
    if (src == DefaultRootWindow(d) && dst != src && trace("XCopyArea", w, h, frames_ready(w, h))) {
        XImage *img = make_image(d, sx, sy, w, h);
        if (img) {
            XPutImage(d, dst, gc, img, 0, 0, dx, dy, w, h);
            XDestroyImage(img);
            return 1;
        }
    }
    return real(d, src, dst, gc, sx, sy, w, h, dx, dy);
}

static int in_meeting(void)
{
    static int v = -1;
    if (v < 0) {  // Wine sets the Windows command line after startup, so look when first needed
        char buf[4096];
        int fd = open("/proc/self/cmdline", O_RDONLY | O_CLOEXEC);
        ssize_t n = fd >= 0 ? read(fd, buf, sizeof buf) : 0;
        if (fd >= 0) close(fd);
        v = in_wine && n > 0 && memmem(buf, n, "wemeet.dll", 10) != NULL;
    }
    return v;
}

// Remember the windows whose input shape we emptied; returns whether w was one of them. Do not hold the
// lock across Xlib calls: Wine reads the screen with the display locked, and the two would deadlock.
static int mark_emptied(Window w, int empty)
{
    static Window emptied[16];
    static unsigned next;
    unsigned i = 0;
    pthread_mutex_lock(&lock);
    while (i < 16 && emptied[i] != w) i++;
    if (empty && i == 16) emptied[next++ % 16] = w;
    if (!empty && i < 16) emptied[i] = None;
    pthread_mutex_unlock(&lock);
    return i < 16;
}

void watch_strip(unsigned long body, unsigned long strip, int width, int height);  // wecom-caption.c

// Wine 12 with the patches in patches/ draws WeCom's title bar in a window of its own above the body, but does not
// give it the body's rounded corners, so both top corners show stale white pixels. Copy the body's shape to the
// title bar's clip shape, which Wine does not use. Undo it once the body is a plain rectangle again: a leftover
// clip would cut off the window buttons after maximizing.
static void clip_caption(Display *d, Window w)
{
    Window root, frame, *kids = NULL;
    XWindowAttributes a[8];
    unsigned n = 0, i, j, k;
    if (!XQueryTree(d, w, &root, &frame, &kids, &n)) return;
    if (kids) XFree(kids);
    kids = NULL;
    if (frame == root || !XQueryTree(d, frame, &root, &root, &kids, &n)) return;
    if (n > 8) n = 8;
    for (i = 0; i < n; i++)
        if (!XGetWindowAttributes(d, kids[i], &a[i])) a[i].height = 0;
    for (i = 0; i < n; i++) {
        // Wine can replace the window of the body. The old one stays below for a while, unmapped and maybe with another size.
        for (j = n, k = 0; k < n; k++)
            if (a[i].height && a[i].depth == 32 && a[k].height >= 3 * a[i].height && a[i].x == a[k].x && a[i].y == a[k].y &&
                (j == n || a[k].map_state != IsUnmapped)) j = k;
        if (j < n) {
            int shaped, clipped, x, y;
            unsigned cx, cy;
            if (!XShapeQueryExtents(d, kids[j], &shaped, &x, &y, &cx, &cy, &clipped, &x, &y, &cx, &cy)) continue;
            if (shaped) XShapeCombineShape(d, kids[i], ShapeClip, 0, 0, kids[j], ShapeBounding, ShapeSet);
            else XShapeCombineMask(d, kids[i], ShapeClip, 0, 0, None, ShapeSet);
            watch_strip(kids[j], kids[i], a[i].width, a[i].height);
        }
    }
    if (kids) XFree(kids);
}

static Display *gdi;  // the connection Wine draws with; it ignores errors from vanished windows there, but not elsewhere

// Wine sets the shape of the body on the drawing connection or on the one of the window's thread. Either can come last.
static void shape_changed(Display *d, Window w)
{
    if (!in_wine || !gdi) return;
    if (d != gdi) XSync(d, False);
    clip_caption(gdi, w);
}

// Xwayland (seen on 24.1.15 and 26.1.0) loses the contents of a window whose bounding shape is emptied
// and set again, which left the sharing toolbar mostly blank. Wine empties the shape of fully
// transparent windows only to make them click-through, so empty the input shape instead.
void XShapeCombineRectangles(Display *d, Window w, int kind, int xo, int yo, XRectangle *r, int n, int op, int ord)
{
    static __typeof__(&XShapeCombineRectangles) real;
    XWindowAttributes a;
    if (!real) real = (__typeof__(real))dlsym(RTLD_NEXT, "XShapeCombineRectangles");
    if (kind == ShapeBounding && op == ShapeSet && in_meeting()) {
        if (n > 0) {
            if (mark_emptied(w, 0)) XShapeCombineMask(d, w, ShapeInput, 0, 0, None, ShapeSet);
        } else if (XGetWindowAttributes(d, w, &a) && a.depth == 32) {
            mark_emptied(w, 1);
            kind = ShapeInput;
        }
    }
    real(d, w, kind, xo, yo, r, n, op, ord);
    if (kind == ShapeBounding) shape_changed(d, w);
}

void XShapeCombineMask(Display *d, Window w, int kind, int xo, int yo, Pixmap src, int op)
{
    static __typeof__(&XShapeCombineMask) real;
    if (!real) real = (__typeof__(real))dlsym(RTLD_NEXT, "XShapeCombineMask");
    real(d, w, kind, xo, yo, src, op);
    if (kind != ShapeBounding) return;
    if (in_wine && src) gdi = d;  // Wine draws masks on this connection only
    shape_changed(d, w);
}
