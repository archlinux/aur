#include <gtk/gtk.h>
#include <webkit2/webkit2.h>
#include <stdlib.h>

// 1. Игнорируем ошибку отмены редиректов
static gboolean on_load_failed(WebKitWebView *web_view, WebKitLoadEvent load_event, gchar *failing_uri, GError *error, gpointer user_data) {
    if (g_error_matches(error, WEBKIT_NETWORK_ERROR, WEBKIT_NETWORK_ERROR_CANCELLED)) {
        return TRUE;
    }
    return FALSE;
}

// 2. Обработка всплывающих окон (OAuth)
static GtkWidget* on_create_popup(WebKitWebView *web_view, WebKitNavigationAction *navigation_action, gpointer user_data) {
    GtkWidget *popup_window = gtk_window_new(GTK_WINDOW_TOPLEVEL);
    gtk_window_set_default_size(GTK_WINDOW(popup_window), 500, 650);
    gtk_window_set_position(GTK_WINDOW(popup_window), GTK_WIN_POS_CENTER);
    gtk_window_set_title(GTK_WINDOW(popup_window), "Вход / Авторизация");

    WebKitWebView *popup_view = WEBKIT_WEB_VIEW(webkit_web_view_new_with_context(webkit_web_view_get_context(web_view)));
    webkit_web_view_set_settings(popup_view, webkit_web_view_get_settings(web_view));

    gtk_container_add(GTK_CONTAINER(popup_window), GTK_WIDGET(popup_view));

    g_signal_connect_swapped(popup_view, "close", G_CALLBACK(gtk_widget_destroy), popup_window);
    g_signal_connect(popup_view, "load-failed", G_CALLBACK(on_load_failed), NULL);

    gtk_widget_show_all(popup_window);
    return GTK_WIDGET(popup_view);
}

int main(int argc, char *argv[]) {
    gtk_init(&argc, &argv);

    // Флаг --disable-gpu
    for (int i = 1; i < argc; i++) {
        if (g_strcmp0(argv[i], "--disable-gpu") == 0) {
            g_setenv("WEBKIT_DISABLE_COMPOSITING_MODE", "1", TRUE);
            g_setenv("LIBGL_ALWAYS_SOFTWARE", "1", TRUE);
            g_setenv("WEBKIT_DISABLE_DMABUF_RENDERER", "1", TRUE);
        }
    }

    // Постоянные пути для куков и кеша
    const char *home = g_get_user_data_dir();
    char *data_dir = g_build_filename(home, "arena.ai", "data", NULL);
    char *cache_dir = g_build_filename(home, "arena.ai", "cache", NULL);

    WebKitWebsiteDataManager *data_manager = webkit_website_data_manager_new(
        "base-data-directory", data_dir,
        "base-cache-directory", cache_dir,
        NULL
    );

    WebKitWebContext *context = webkit_web_context_new_with_website_data_manager(data_manager);

    // Куки: обязаны быть персистентными и принимать ВСЁ (включая сторонние iframe от Cloudflare)
    WebKitCookieManager *cookie_manager = webkit_website_data_manager_get_cookie_manager(data_manager);
    char *cookie_file = g_build_filename(data_dir, "cookies.sqlite", NULL);
    webkit_cookie_manager_set_persistent_storage(cookie_manager, cookie_file, WEBKIT_COOKIE_PERSISTENT_STORAGE_SQLITE);
    webkit_cookie_manager_set_accept_policy(cookie_manager, WEBKIT_COOKIE_POLICY_ACCEPT_ALWAYS);

    // Настройки WebKit
    WebKitSettings *settings = webkit_settings_new();

    // ВАЖНО: Честный User-Agent от родного для Linux браузера Epiphany (GNOME Web).
    // Cloudflare знает его движок и не считает расхождение в API попыткой взлома!
    webkit_settings_set_user_agent(settings, "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.0 Safari/605.1.15 Epiphany/46.0");

    // Включаем необходимые для прохождения проверок фичи
    webkit_settings_set_enable_javascript(settings, TRUE);
    webkit_settings_set_enable_webgl(settings, TRUE);
    webkit_settings_set_enable_developer_extras(settings, TRUE);
    webkit_settings_set_javascript_can_open_windows_automatically(settings, TRUE);
    webkit_settings_set_enable_html5_local_storage(settings, TRUE);
    webkit_settings_set_enable_html5_database(settings, TRUE);

    // Главное окно
    GtkWidget *window = gtk_window_new(GTK_WINDOW_TOPLEVEL);
    gtk_window_set_default_size(GTK_WINDOW(window), 1280, 850);
    gtk_window_set_title(GTK_WINDOW(window), "Arena AI");

    GtkWidget *web_view = g_object_new(WEBKIT_TYPE_WEB_VIEW,
                                       "web-context", context,
                                       "settings", settings,
                                       NULL);

    // Сигналы
    g_signal_connect(web_view, "load-failed", G_CALLBACK(on_load_failed), NULL);
    g_signal_connect(web_view, "create", G_CALLBACK(on_create_popup), NULL);
    g_signal_connect(window, "destroy", G_CALLBACK(gtk_main_quit), NULL);

    gtk_container_add(GTK_CONTAINER(window), web_view);

    // Убираем флаг автоматизации (на случай паранойи Cloudflare)
    WebKitUserContentManager *ucm = webkit_web_view_get_user_content_manager(WEBKIT_WEB_VIEW(web_view));
    WebKitUserScript *script = webkit_user_script_new(
        "Object.defineProperty(navigator, 'webdriver', {get: () => undefined});",
                                                      WEBKIT_USER_CONTENT_INJECT_TOP_FRAME,
                                                      WEBKIT_USER_SCRIPT_INJECT_AT_DOCUMENT_START,
                                                      NULL, NULL
    );
    webkit_user_content_manager_add_script(ucm, script);

    // Грузим сайт
    webkit_web_view_load_uri(WEBKIT_WEB_VIEW(web_view), "https://arena.ai");

    gtk_widget_show_all(window);
    gtk_main();

    return 0;
}
