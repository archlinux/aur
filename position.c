
#include <X11/Xatom.h>
#include <X11/Xlib.h>
#include <X11/Xutil.h>
#include <X11/extensions/Xrandr.h>
#include <errno.h>
#include <limits.h>
#include <poll.h>
#include <stdbool.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <strings.h>
#include <sys/inotify.h>
#include <unistd.h>

typedef struct { int x, y, width, height; } Rect;

static const char *anchor_file;
static bool logged_caret_placement;
static Window rescued[16];

static bool read_anchor(Rect *anchor) {
    FILE *file = fopen(anchor_file, "r");
    if (!file) return false;
    int result = fscanf(file, "%d %d %d %d", &anchor->x, &anchor->y, &anchor->width, &anchor->height);
    fclose(file);
    return result == 4 && anchor->width > 0 && anchor->width < 4096 &&
           anchor->height > 0 && anchor->height < 1024 &&
           anchor->x > -65536 && anchor->x < 65536 &&
           anchor->y > -65536 && anchor->y < 65536;
}

static void remember(Window window) {
    int vacant = -1;
    for (int i = 0; i < 16; ++i) {
        if (rescued[i] == window) return;
        if (!rescued[i] && vacant < 0) vacant = i;
    }
    if (vacant >= 0) rescued[vacant] = window;
}

static void forget(Window window) {
    for (int i = 0; i < 16; ++i)
        if (rescued[i] == window) rescued[i] = None;
}

static int ignore_x_error(Display *display, XErrorEvent *error) {
    (void)display;
    (void)error;
    return 0;
}

static bool is_sogou_panel(Display *display, Window window, Atom pid_atom) {
    Atom type;
    int format;
    unsigned long count, remaining;
    unsigned char *bytes = NULL;
    bool has_pid = XGetWindowProperty(display, window, pid_atom, 0, 1, False, XA_CARDINAL,
                   &type, &format, &count, &remaining, &bytes) == Success &&
                   bytes && format == 32 && count == 1;
    unsigned long pid = has_pid ? *(unsigned long *)bytes : 0;
    if (bytes) XFree(bytes);
    if (!pid) return false;

    XClassHint hint = {0};
    XGetClassHint(display, window, &hint);
    bool matched = hint.res_class && strcasecmp(hint.res_class, "cpis-panel-service") == 0;
    if (hint.res_name) XFree(hint.res_name);
    if (hint.res_class) XFree(hint.res_class);
    if (!matched) return false;

    /* Look up each window owner so panel restarts need no service restart. */
    const char panel_executable[] = "/usr/bin/cpis-panel-service";
    char proc_path[64], target[PATH_MAX];
    int length = snprintf(proc_path, sizeof(proc_path), "/proc/%lu/exe", pid);
    if (length < 0 || (size_t)length >= sizeof(proc_path)) return false;

    ssize_t size = readlink(proc_path, target, sizeof(target) - 1);
    if (size < 0 || (size_t)size >= sizeof(target) - 1) return false;
    target[size] = '\0';
    return strcmp(target, panel_executable) == 0;
}

static bool is_utility(Display *display, Window window) {
    Atom property = XInternAtom(display, "_NET_WM_WINDOW_TYPE", True);
    Atom utility = XInternAtom(display, "_NET_WM_WINDOW_TYPE_UTILITY", True);
    if (!property || !utility) return false;
    unsigned char *data = NULL;
    Atom type;
    int format;
    unsigned long size, remaining;
    bool found = false;
    if (XGetWindowProperty(display, window, property, 0, 16, False, XA_ATOM,
                           &type, &format, &size, &remaining, &data) == Success && data && format == 32) {
        const unsigned long *atoms = (const unsigned long *)data;
        for (unsigned long i = 0; i < size; ++i) if (atoms[i] == utility) found = true;
    }
    if (data) XFree(data);
    return found;
}

static bool has_larger_sogou_utility(Display *display, Window root, Window window,
                                    Atom pid_atom, long area) {
    Window returned_root, parent, *children = NULL;
    unsigned int count = 0;
    if (!XQueryTree(display, root, &returned_root, &parent, &children, &count)) return false;
    bool larger = false;
    for (unsigned int i = 0; i < count && !larger; ++i) {
        Window other = children[i];
        XWindowAttributes attr;
        larger = other != window && XGetWindowAttributes(display, other, &attr) &&
                 attr.override_redirect && attr.map_state == IsViewable &&
                 (long)attr.width * attr.height > area &&
                 is_sogou_panel(display, other, pid_atom) && is_utility(display, other);
    }
    if (children) XFree(children);
    return larger;
}

static bool intersects(Rect a, Rect b) {
    return a.x < b.x + b.width && a.x + a.width > b.x &&
           a.y < b.y + b.height && a.y + a.height > b.y;
}

static int clamp(int value, int minimum, int maximum) {
    if (maximum < minimum || value < minimum) return minimum;
    return value > maximum ? maximum : value;
}

static Rect monitor_rect(XRRMonitorInfo monitor) {
    return (Rect){monitor.x, monitor.y, monitor.width, monitor.height};
}

static void place_candidate(Display *display, Window root, Window window, Atom pid_atom) {
    XWindowAttributes attr;
    if (!XGetWindowAttributes(display, window, &attr) || !attr.override_redirect ||
        attr.map_state != IsViewable || attr.width < 8 || attr.height < 8 ||
        !is_sogou_panel(display, window, pid_atom)) return;

    Rect candidate = {attr.x, attr.y, attr.width, attr.height};
    int screen = DefaultScreen(display);
    Rect desktop = {0, 0, DisplayWidth(display, screen), DisplayHeight(display, screen)};
    int count = 0;
    XRRMonitorInfo *monitors = XRRGetMonitors(display, root, True, &count);
    bool outside = count || !intersects(candidate, desktop);
    for (int i = 0; outside && i < count; ++i) {
        if (intersects(candidate, monitor_rect(monitors[i]))) outside = false;
    }
    Rect caret;
    bool have_caret = read_anchor(&caret) && is_utility(display, window) &&
                     !has_larger_sogou_utility(display, root, window, pid_atom,
                                               (long)attr.width * attr.height);
    Rect caret_output = desktop;
    if (count) {
        bool found = false;
        for (int i = 0; have_caret && i < count; ++i) {
            Rect output = monitor_rect(monitors[i]);
            if (!intersects(caret, output)) continue;
            caret_output = output;
            found = true;
            break;
        }
        have_caret = found;
    } else if (have_caret) {
        have_caret = intersects(caret, desktop);
    }
    if (have_caret) {
        remember(window);
        int x = clamp(caret.x, caret_output.x + 12,
                      caret_output.x + caret_output.width - candidate.width - 12);
        int y = caret.y + caret.height + 5;
        if (y + candidate.height > caret_output.y + caret_output.height - 12)
            y = caret.y - candidate.height - 5;
        y = clamp(y, caret_output.y + 12, caret_output.y + caret_output.height - candidate.height - 12);
        if (x != candidate.x || y != candidate.y) {
            XMoveWindow(display, window, x, y);
            XRaiseWindow(display, window);
            XFlush(display);
            if (!logged_caret_placement) {
                fputs("Placed Sogou candidate at the KWin caret\n", stderr);
                logged_caret_placement = true;
            }
        }
        if (monitors) XRRFreeMonitors(monitors);
        return;
    }
    if (!outside) {
        if (monitors) XRRFreeMonitors(monitors);
        return;
    }

    Window actual_root, child;
    int mouse_x = 0, mouse_y = 0, relative_x, relative_y;
    unsigned int mouse_mask;
    bool have_pointer = XQueryPointer(display, root, &actual_root, &child, &mouse_x, &mouse_y,
                                      &relative_x, &relative_y, &mouse_mask);
    Rect cursor = {mouse_x, mouse_y, 1, 1};
    Rect output = count ? monitor_rect(monitors[0]) : desktop;
    for (int i = 0; i < count; ++i) {
        if (monitors[i].primary) output = monitor_rect(monitors[i]);
    }
    for (int i = 0; have_pointer && i < count; ++i) {
        if (!intersects(cursor, monitor_rect(monitors[i]))) continue;
        output = monitor_rect(monitors[i]);
        break;
    }
    if (monitors) XRRFreeMonitors(monitors);
    bool pointer_here = have_pointer && intersects(cursor, output);
    int x = pointer_here ? mouse_x + 5 : output.x + (output.width - candidate.width) / 2;
    int y = pointer_here ? mouse_y + 24 : output.y + output.height / 2;
    x = clamp(x, output.x + 12, output.x + output.width - candidate.width - 12);
    y = clamp(y, output.y + 12, output.y + output.height - candidate.height - 12);
    XMoveWindow(display, window, x, y);
    XRaiseWindow(display, window);
    XFlush(display);
    fprintf(stderr, "Corrected candidate position: %d,%d -> %d,%d (%dx%d)\n",
            candidate.x, candidate.y, x, y, candidate.width, candidate.height);
}

int main(int argc, char **argv) {
    if (argc != 3) return 2;
    anchor_file = argv[2];
    int notifications = inotify_init1(IN_CLOEXEC | IN_NONBLOCK);
    if (notifications < 0) return 3;
    if (inotify_add_watch(notifications, argv[1], IN_MOVED_TO | IN_DELETE) < 0) return 4;
    Display *display = XOpenDisplay(NULL);
    if (!display) {
        fputs("Cannot connect to XWayland display\n", stderr);
        return 1;
    }
    XSetErrorHandler(ignore_x_error);
    Window root = DefaultRootWindow(display);
    Atom pid_atom = XInternAtom(display, "_NET_WM_PID", False);
    XSelectInput(display, root, SubstructureNotifyMask);
    Window returned_root, parent, *children = NULL;
    unsigned int count = 0;
    if (XQueryTree(display, root, &returned_root, &parent, &children, &count)) {
        for (unsigned int i = 0; i < count; ++i)
            place_candidate(display, root, children[i], pid_atom);
        if (children) XFree(children);
    }
    fputs("Watching off-screen Sogou candidates and KWin caret changes\n", stderr);
    struct pollfd inputs[] = {{ConnectionNumber(display), POLLIN, 0}, {notifications, POLLIN, 0}};
    for (;;) {
        while (XPending(display)) {
            XEvent event;
            XNextEvent(display, &event);
            if (event.type == MapNotify)
                place_candidate(display, root, event.xmap.window, pid_atom);
            if (event.type == ConfigureNotify)
                place_candidate(display, root, event.xconfigure.window, pid_atom);
            if (event.type == UnmapNotify) forget(event.xunmap.window);
            if (event.type == DestroyNotify) forget(event.xdestroywindow.window);
        }
        if (poll(inputs, 2, -1) < 0) {
            if (errno == EINTR) continue;
            return 5;
        }
        if (inputs[0].revents & (POLLERR | POLLHUP | POLLNVAL)) return 6;
        if (inputs[1].revents & (POLLERR | POLLHUP | POLLNVAL)) return 7;
        if (inputs[1].revents & POLLIN) {
            char buffer[4096];
            while (read(notifications, buffer, sizeof(buffer)) > 0) {}
            for (int i = 0; i < 16; ++i)
                if (rescued[i]) place_candidate(display, root, rescued[i], pid_atom);
        }
    }
}
