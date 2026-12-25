// Wine 12 with the patches in patches/ shows the title strip of WeCom's windows (28 pixels, with the window buttons and the tabs of the
// workbench) in a window of its own above the body, blended with a copy of what the body shows below it. Once a web page
// of another process is inside the body, Wine draws into the body directly and does not renew that copy when a child window
// or the other process has drawn. The tabs then stay invisible until something else redraws the strip.
// Watch the body with the X damage extension and send the strip an expose event, which makes Wine blend it again. Do so only when
// the pixels below the strip have changed, otherwise two windows could keep redrawing each other.
// Linked into the shim. Uses XCB, because an error on an Xlib connection would end up in Wine's error handler and end the program.
#include <pthread.h>
#include <signal.h>
#include <stdlib.h>
#include <string.h>
#include <unistd.h>
#include <xcb/damage.h>
#include <xcb/xcb.h>

static xcb_connection_t *conn;
static int damage_event;
static struct strip {
    xcb_window_t body, strip;
    xcb_damage_damage_t damage;
    uint16_t width, height;
    int stale;
    xcb_get_image_reply_t *pixels;  // of the body below the strip, when the strip was last redrawn
} strips[32];
static pthread_mutex_t strips_lock = PTHREAD_MUTEX_INITIALIZER;

// Remember what the body shows below the strip. Returns 0 if that is what it showed before.
static int changed(struct strip *s)
{
    xcb_get_image_reply_t *now = xcb_get_image_reply(conn, xcb_get_image(conn, XCB_IMAGE_FORMAT_Z_PIXMAP, s->body, 0, 0,
                                                                         s->width, s->height, ~0u), NULL);
    int length = now ? xcb_get_image_data_length(now) : 0;
    if (!now) return 0;  // the body is gone or not visible
    if (s->pixels && xcb_get_image_data_length(s->pixels) == length &&
        !memcmp(xcb_get_image_data(s->pixels), xcb_get_image_data(now), length)) {
        free(now);
        return 0;
    }
    free(s->pixels);
    s->pixels = now;
    return 1;
}

static void *watch(void *unused)
{
    xcb_generic_event_t *event;
    (void)unused;
    while ((event = xcb_wait_for_event(conn))) {
        pthread_mutex_lock(&strips_lock);
        for (; event; event = xcb_poll_for_queued_event(conn)) {
            xcb_damage_notify_event_t *n = (void *)event;
            if ((event->response_type & 0x7f) == damage_event) {
                xcb_damage_subtract(conn, n->damage, XCB_NONE, XCB_NONE);
                for (int i = 0; i < 32; i++)
                    if (strips[i].damage == n->damage && n->area.y < strips[i].height) strips[i].stale = 1;
            } else if ((event->response_type & 0x7f) == XCB_DESTROY_NOTIFY) {
                for (int i = 0; i < 32; i++)
                    if (strips[i].body == ((xcb_destroy_notify_event_t *)event)->window) {
                        free(strips[i].pixels);
                        strips[i] = (struct strip){0};
                    }
            }
            free(event);
        }
        for (int i = 0; i < 32; i++) {
            if (!strips[i].stale) continue;
            strips[i].stale = 0;
            if (!changed(&strips[i])) continue;
            // The server reads 32 bytes, whatever the event.
            union { xcb_expose_event_t expose; char bytes[32]; } e = {.expose = {.response_type = XCB_EXPOSE,
                .window = strips[i].strip, .width = strips[i].width, .height = strips[i].height}};
            xcb_send_event(conn, 0, strips[i].strip, XCB_EVENT_MASK_EXPOSURE, e.bytes);
        }
        pthread_mutex_unlock(&strips_lock);
        xcb_flush(conn);
        usleep(10000);  // at most 100 times a second
    }
    return NULL;
}

static void start(void)
{
    const xcb_query_extension_reply_t *ext;
    pthread_t thread;
    sigset_t all, old;
    xcb_connection_t *c = xcb_connect(NULL, NULL);
    if (xcb_connection_has_error(c) || !(ext = xcb_get_extension_data(c, &xcb_damage_id)) || !ext->present) {
        xcb_disconnect(c);
        return;
    }
    free(xcb_damage_query_version_reply(c, xcb_damage_query_version(c, 1, 1), NULL));
    damage_event = ext->first_event + XCB_DAMAGE_NOTIFY;
    conn = c;
    sigfillset(&all);  // Wine's signal handlers must not run on a thread that Wine does not know
    pthread_sigmask(SIG_SETMASK, &all, &old);
    if (pthread_create(&thread, NULL, watch, NULL)) conn = NULL;
    else pthread_detach(thread);
    pthread_sigmask(SIG_SETMASK, &old, NULL);
}

// Called whenever the shape of a body or of a strip changes, which includes the first drawing of each strip.
void watch_strip(unsigned long body, unsigned long strip, int width, int height)
{
    static pthread_once_t once = PTHREAD_ONCE_INIT;
    int i = 0;
    pthread_once(&once, start);
    if (!conn) return;
    pthread_mutex_lock(&strips_lock);
    while (i < 32 && strips[i].body != body) i++;
    if (i == 32) {
        const uint32_t events = XCB_EVENT_MASK_STRUCTURE_NOTIFY;
        for (i = 0; i < 31 && strips[i].body; i++);  // a free place, or the last one
        xcb_change_window_attributes(conn, body, XCB_CW_EVENT_MASK, &events);
    } else if (strips[i].strip == strip && strips[i].width == width && strips[i].height == height) goto done;
    if (strips[i].damage) xcb_damage_destroy(conn, strips[i].damage);
    free(strips[i].pixels);
    strips[i] = (struct strip){body, strip, xcb_generate_id(conn), width, height, 0, NULL};
    xcb_damage_create(conn, strips[i].damage, body, XCB_DAMAGE_REPORT_LEVEL_BOUNDING_BOX);  // reports the whole window at first
    xcb_flush(conn);
done:
    pthread_mutex_unlock(&strips_lock);
}
