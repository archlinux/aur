#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>
#include <locale.h>
#include <wchar.h>
#include <termios.h>
#include <errno.h>
#include <sys/ioctl.h>
#include <stdint.h>
#include <string.h>
#include <sys/time.h>
#include "game_objects.h"
#include <math.h>
#include <signal.h>


struct termios saved_tio;
struct winsize wnd;

uint8_t running = 1;

struct {
    uint32_t h;
    uint32_t w;
    uint64_t s;
    uint64_t l;

    uint8_t *screen; // Потом можно будет вооюше убрпть это
    uint8_t *cout;
} games;



typedef enum {
    state_start = 0,
    state_running = 1,
    state_death = 2,
} game_states;

struct {
    game_states state;         // Current game state
    uint64_t time_start;       // Game start time

    uint8_t space;             // Jump control
    uint8_t crouch;            // Crouch control

    uint64_t score;            // Player's score
    double_t speed;            // Game speed

    double_t x;                // Horizontal position of the player
    double_t y;                // Vertical position of the player
    int32_t dy;                // Vertical velocity

    uint64_t jump_stamp;       // Time jump_stamp for tracking jumps
    uint64_t crouch_stamp;     // Time jump_stamp for tracking crouchs

    uint64_t dn_new;           // Day-night transition flag
    uint8_t dn_mask;           // Mask for day-night effect
    uint64_t day_night;        // Timer for day-night cycle
    uint8_t moon_phase;        // Current moon phase

    uint8_t *screen;           // Screen buffer
    uint32_t *ground;          // Ground buffer
    uint64_t ground_size;      // Ground buffer size

    // Enemy data
    struct enemy_st {
        uint8_t e_type;     // Type of enemy
        double_t e_x;          // Enemy's x position
        int32_t e_y;           // Enemy's y position
    } enemies[ENEMY_COUNT];

    // Cloud data
    struct cloud_st {
        uint8_t c_type;        // Type of cloud
        double_t c_x;          // Cloud's x position
        int32_t c_y;           // Cloud's y position
        double_t c_speed;      // Cloud's speed
    } clouds[CLOUD_COUNT];
} gamed;


void term_sig(int signal) {
    (void)signal;
    running = 0;
}
int32_t inline term_init() {
    struct termios t;
    // setlocale(LC_CTYPE, "");

    signal(SIGINT, term_sig);
    signal(SIGTERM, term_sig);

    if (tcgetattr(STDIN_FILENO, &saved_tio) == -1) return -1;
    t = saved_tio;
    t.c_lflag &= ~(ICANON | ECHO);
    t.c_cc[VMIN] = 0;
    t.c_cc[VTIME] = 0;
    if (tcsetattr(STDIN_FILENO, TCSANOW, &t) == -1) return -1;
     
    return 0;
}
void inline term_restore() {
    tcsetattr(STDIN_FILENO, TCSANOW, &saved_tio);
}

void inline draw_scene() {
    char *p = games.cout;
    p += snprintf(p, 4, "\x1b[H");

    for (int i = games.h; i-- > 0;) {
        uint8_t *raw = games.screen + i * games.w;
        for (int j = 0; j < games.w; j++) {
            uint8_t b = raw[j] ^ gamed.dn_mask;

            *p++ = 0xE2;
            *p++ = 0xA0 | (b >> 6);
            *p++ = 0x80 | (b & 0x3F);
        }
        if (i != 0) *p++ = '\n';
    }
    fwrite(games.cout, 1, games.l, stdout);
    fflush(stdout);
}
void drawing_back(int32_t x, int32_t y, int32_t w, int32_t h, const uint8_t *background) {
    if (x >= (int32_t)games.w || y >= (int32_t)games.h) return;
    if (x + w <= 0 || y + h <= 0) return;

    int32_t p_x = 0;
    int32_t p_y = 0;

    if (x < 0) {
        p_x = -x;
        x = 0;
    }

    if (y < 0) {
        p_y = -y;
        y = 0;
    }

    uint32_t d_x = games.w - x;
    uint32_t d_y = games.h - y;

    if (d_x > w - p_x) d_x = w - p_x;
    if (d_y > h - p_y) d_y = h - p_y;

    const uint32_t byx = d_x >> 2;
    const uint32_t bix = byx << 2;

    d_x &= 3;

    for (uint32_t _y = 0; _y < d_y; ++_y) {
        uint8_t *screen_raw = games.screen + (_y + y) * games.w + x;
        const uint8_t *object_raw = background + (h - _y - p_y - 1) * w + p_x;

        for (uint32_t _x = 0; _x < byx; ++_x) {
            uint32_t a, b;

            memcpy(&a, screen_raw + _x * 4, 4);
            memcpy(&b, object_raw + _x * 4, 4);

            a &= b;

            memcpy(screen_raw + _x * 4, &a, 4);
        }

        screen_raw += bix;
        object_raw += bix;

        for (uint32_t _x = 0; _x < d_x; ++_x)
            screen_raw[_x] &= object_raw[_x];
    }
}
void drawing_objects(int32_t x, int32_t y, int32_t w, int32_t h, const uint8_t *object) {
    if (x >= (int32_t)games.w || y >= (int32_t)games.h) return;
    if (x + w <= 0 || y + h <= 0) return;

    int32_t p_x = 0;
    int32_t p_y = 0;

    if (x < 0) {
        p_x = -x;
        x = 0;
    }

    if (y < 0) {
        p_y = -y;
        y = 0;
    }

    uint32_t d_x = games.w - x;
    uint32_t d_y = games.h - y;

    if (d_x > w - p_x) d_x = w - p_x;
    if (d_y > h - p_y) d_y = h - p_y;

    const uint32_t byx = d_x >> 2;
    const uint32_t bix = byx << 2;

    d_x &= 3;

    for (uint32_t _y = 0; _y < d_y; ++_y) {
        uint8_t *screen_raw = games.screen + (_y + y) * games.w + x;
        const uint8_t *object_raw = object + (h - _y - p_y - 1) * w + p_x;

        for (uint32_t _x = 0; _x < byx; ++_x) {
            uint32_t a, b;

            memcpy(&a, screen_raw + _x * 4, 4);
            memcpy(&b, object_raw + _x * 4, 4);

            a |= b;

            memcpy(screen_raw + _x * 4, &a, 4);
        }

        screen_raw += bix;
        object_raw += bix;

        for (uint32_t _x = 0; _x < d_x; ++_x)
            screen_raw[_x] |= object_raw[_x];
    }
}

uint64_t get_time() {
    struct timeval tv;
    gettimeofday(&tv, NULL);
    return tv.tv_sec * 1000 + tv.tv_usec / 1000;
}

void inline handler_window() {
    if (ioctl(STDOUT_FILENO, TIOCGWINSZ, &wnd) == -1) return;
    if (wnd.ws_col == 0) return;

    uint32_t _h = wnd.ws_row > 25 ? 25 : (wnd.ws_row < 6? 6 : wnd.ws_row);
    uint32_t _w = wnd.ws_col < 16 ? 16 : wnd.ws_col;

    if (_h == games.h && _w == games.w) goto end;
    
    system("clear");
    games.h = _h;
    games.w = _w;
    

    if (games.screen != NULL) free(games.screen);
    if (games.cout != NULL) free(games.cout);
    games.s = games.w * games.h;
    games.l = games.h * (games.w * 3 + 1) + 2;
    games.screen = malloc(games.s);
    games.cout = malloc(games.l);

    end:
    memset(games.screen, 0x00, games.s);
}

void static inline handler_keyboard() {
    uint8_t space = 0;
    uint8_t crouch = 0;
    // Preserve partial escape sequences across frames.
    static enum { NORMAL, ESCAPE, CSI, SS3 } parser = NORMAL;
    static int plain = 1;
    static uint64_t escape_stamp;
    unsigned char buf[256];
    ssize_t n;
    if (parser != NORMAL && get_time() - escape_stamp > 100)
        parser = NORMAL;
    while ((n = read(STDIN_FILENO, buf, sizeof buf)) > 0) {
        for (ssize_t i = 0; i < n; ++i) {
            unsigned char c = buf[i];
            if (c == 27) {
                parser = ESCAPE;
                escape_stamp = get_time();
                continue;
            }
            if (parser == ESCAPE) {
                parser = c == '[' ? CSI : c == 'O' ? SS3 : NORMAL;
                plain = 1;
                continue;
            }
            if (parser == CSI || parser == SS3) {
                if (c >= 0x40 && c <= 0x7e) {
                    if (plain && c == 'A') space = 1;
                    if (plain && c == 'B') crouch = 1;
                    parser = NORMAL;
                } else if (c >= 0x20 && c <= 0x3f) {
                    plain = 0;
                } else {
                    parser = NORMAL;
                }
                continue;
            }
            switch (c) {
                case '\n': case '\r': case ' ': space = 1; break;
                case 'r': gamed.state = state_start; break;
                default: break;
            }
        }
    }
    if (n < 0 && errno != EAGAIN && errno != EWOULDBLOCK && errno != EINTR)
        running = 0;
    if (gamed.state != state_running && (space || crouch)) {
        gamed.state = state_running;
        gamed.time_start = get_time();

        const int32_t center_x = games.w - 1;
        const int32_t center_y = games.h - 1;
        gamed.day_night = (uint64_t) ((double) get_time() - sqrt(center_x * center_x + center_y * center_y) * 4);
        gamed.dn_new = 0;
        gamed.dn_mask = 0xFF;
        for (int e = 0; e < ENEMY_COUNT; ++e)
            gamed.enemies[e].e_type = 0;
    }
    gamed.space = space;
    gamed.crouch = crouch;
    if (crouch) gamed.crouch_stamp = get_time();
}

void inline handler_movement() {
    const uint64_t score = (get_time() - gamed.time_start) / 50;
    double_t speed = 3.0 + (double_t) score / 600.0;
    if (speed > 7) speed = 7;

    if (gamed.state == state_start) speed = 3;
    if (gamed.state == state_death) {
        gamed.score = 0;
        gamed.speed = 0;
        return;
    }

    // Jump Calculations
    if (gamed.jump_stamp != 0) {
        double_t dt = (double_t) (score - gamed.jump_stamp) / 2.0;
        dt = (-dt + 8) * dt;
        gamed.y = dt > 0 ? dt : 0;
        if (gamed.crouch) gamed.jump_stamp -= 2;
    }

    // Crouch Calculations
    if (gamed.crouch_stamp && get_time() - gamed.crouch_stamp <= CROUCH_TIME)
        gamed.crouch = 1;
    else gamed.crouch_stamp = 0;

    if (gamed.y == 0) gamed.jump_stamp = gamed.space ? score - 2 : 0;
    gamed.score = score;
    gamed.speed = speed;
}

void handler_enemy() {
    double_t mx = 0;
    for (int e = 0; e < ENEMY_COUNT; ++e)
        if (mx < gamed.enemies[e].e_x) mx = gamed.enemies[e].e_x;

    for (int e = 0; e < ENEMY_COUNT; ++e) {
        struct enemy_st *enemy = &gamed.enemies[e];
        if (enemy->e_type == 0) {
            const int32_t min_distance = (gamed.speed) * (ENEMY_MIN_DISTANCE + rand() % 25); // NOLINT(*-narrowing-conversions, *-msc50-cpp)
            enemy->e_type = rand() % ENEMY_TYPES + 1;  // NOLINT(*-msc50-cpp)
            enemy->e_x = games.w;
            if (enemy->e_x < min_distance + mx) enemy->e_x = min_distance + mx;
            if (mx < enemy->e_x) mx = enemy->e_x;
            enemy->e_y = ((rand() & 1) && enemy->e_type == 0) ? 5 : 1;
        }
        if (enemy->e_type < 0 || enemy->e_type > ENEMY_TYPES) return;
        Kind *en = KINDS + enemy->e_type;

        uint8_t *enemy_tile = en->spr[gamed.score & 2 >> 1];
        if (enemy_tile == NULL) enemy_tile = en->spr[(gamed.score & 2 >> 1) ^ 1];

        drawing_objects(enemy->e_x, enemy->e_y, en->w, en->h, enemy_tile);
        enemy->e_x -= gamed.speed;
        if (enemy->e_x + en->w < 0) enemy->e_type = 0;
    }
}
void handler_death() {
    if (gamed.state == state_start) return;

    const uint8_t *tile_dino;

    if (gamed.crouch)
        tile_dino = gamed.score & 2 ? shif_1 : shif_2;
    else
        tile_dino = gamed.score & 2 ? step_1 : step_2;

    uint32_t w = gamed.crouch ? SHIF_W : DINO_W;
    uint32_t h = gamed.crouch ? SHIF_H : DINO_H;

    int32_t pos_y = (int32_t)gamed.y + 1;

    for (uint32_t y = 0; y < h; ++y) {
        int32_t sy = pos_y + y;

        if (sy < 0) continue;
        if (sy >= (int32_t)games.h) break;

        const uint8_t *dino_raw = tile_dino + (h - y - 1) * w;
        const uint8_t *screen_raw = games.screen + sy * games.w;

        for (uint32_t x = 0; x < w && x < games.w; ++x) {
            if (screen_raw[x] & dino_raw[x]) {
                gamed.state = state_death;
                return;
            }
        }
    }
}
void handler_ground() {
    const uint64_t size = games.w / 2 + (games.w % 2 != 0) + 1;
    if (size > gamed.ground_size) {
        gamed.ground_size = size;
        gamed.ground = malloc(GROUND_H * size * sizeof(uint32_t));
        memset(gamed.ground, 0, GROUND_H * size * sizeof(uint32_t));
        for (int y = 0; y < GROUND_H; ++y) {
            uint32_t *_ground_raw = &gamed.ground[y * size];
            for (int x = 0; x < size; ++x) {
                _ground_raw[x] = grounds[y][(rand() & 0x07) == 0x07 ? rand() & 1 : 2];  // NOLINT(*-msc50-cpp)
            }
        }
    }

    for (int y = 0; y < GROUND_H; ++y) {
        uint32_t *_ground_raw = &gamed.ground[y * size];
        const uint8_t *ground_raw = (uint8_t *)_ground_raw;
        uint8_t *screen_raw = games.screen + y * games.w;

        for (int x = 0; x < size * 4 && x < games.w; ++x) {
            screen_raw[x] |= ground_raw[(int32_t)(x + gamed.x) % (size * 4)];
        }
        _ground_raw[(int32_t)((double_t) size - 1 + gamed.x / 4) % size] = grounds[y][(rand() & 0x07) == 0x07 ? rand() & 1 : 2];  // NOLINT(*-msc50-cpp)
    }
    gamed.x = (int32_t) ((int32_t)(gamed.x + gamed.speed) % (size * 4));
}
void handler_moon() {
    if (gamed.state == state_start) return;
    if ((get_time() - gamed.day_night) / 4 > DAY_LIGHT_TIME) {
        gamed.day_night = get_time();
        gamed.dn_new = 1;
    }
    const uint32_t dx = games.w * (double_t)(get_time() - gamed.day_night) / DAY_LIGHT_TIME / 4;

    const uint8_t *phase = phase_4;
    if (!gamed.dn_mask) phase = PHASES[gamed.moon_phase];

    drawing_objects(games.w - dx, games.h - PHASE_H - 2, PHASE_W, PHASE_H, phase);
}
void handler_clouds() {
    double_t mx = 0;
    for (int e = 0; e < CLOUD_COUNT; ++e)
        if (mx < gamed.clouds[e].c_x) mx = gamed.clouds[e].c_x;

    for (int e = 0; e < CLOUD_COUNT; ++e) {
        struct cloud_st *cloud = &gamed.clouds[e];
        if (cloud->c_type == 0) {
            const int32_t min_distance = gamed.speed * (CLOUD_MIN_DISTANCE + rand() % 10); // NOLINT(*-narrowing-conversions, *-msc50-cpp)
            cloud->c_type = 1;
            cloud->c_x = (float_t) games.w;
            if (cloud->c_x < (float_t) min_distance + mx) cloud->c_x = (float_t) min_distance + mx;
            if (mx < cloud->c_x) mx = cloud->c_x;
	    if (games.h - CLOUD_H - 10 == 0) cloud->c_y = 10; 
            else cloud->c_y = 10 + rand() % (games.h - CLOUD_H - 10); // NOLINT(*-msc50-cpp)
            cloud->c_speed = 0.1 + rand() % 15 / 10.0; // NOLINT(*-msc50-cpp)
        }
        drawing_back(cloud->c_x, cloud->c_y, CLOUD_W, CLOUD_H, cloud_m);
        drawing_objects(cloud->c_x, cloud->c_y, CLOUD_W, CLOUD_H, cloud_b);
        cloud->c_x -= cloud->c_speed;
        if (cloud->c_x + CLOUD_W * 4 < 1) cloud->c_type = 0;
    }
}
void handler_player() {
    const uint8_t *tile_dino = NULL;
    const uint8_t *tile_back = NULL;
    uint32_t w = DINO_W, h = DINO_H;
    if (gamed.state != state_death) {
        if (gamed.crouch) tile_dino = gamed.score & 2 ? shif_1 : shif_2;
        else tile_dino = gamed.score & 2 ? step_1 : step_2;
        if (gamed.crouch) tile_back = gamed.score & 2 ? shif_1_r : shif_2_r;
        else tile_back = gamed.score & 2 ? step_1_r : step_2_r;
        if (gamed.crouch) w = SHIF_W;
        if (gamed.crouch) h = SHIF_H;
    } else tile_dino = dead_1;

    if (tile_back != NULL) drawing_back(0, 1 + gamed.y, w, h, tile_back);
    drawing_objects(0, 1 + gamed.y, w, h, tile_dino);
}
void handler_score() {
    if (gamed.state == state_start) return;
    int32_t score = gamed.score;
    uint32_t X = games.w - 4;
    while(score) {
        drawing_objects(X, games.h - DIGIT_H, DIGIT_W, DIGIT_H, DIGITS[score % 10]);
        X -= DIGIT_W;
        score /= 10;
    }
}
void handler_sky() {
    if (!gamed.dn_new) return;
    const uint32_t day_night = (get_time() - gamed.day_night) / 4;

    const int32_t center_x = games.w - 1;
    const int32_t center_y = games.h - 1;

    if (sqrt(center_x * center_x + center_y * center_y) < day_night) {
        if (gamed.dn_new) gamed.dn_mask ^= 0xFF;
        if (gamed.dn_new && !gamed.dn_mask) gamed.moon_phase = (gamed.moon_phase + 1) % MOON_PHASES;
        gamed.dn_new = 0;
        return;
    }

    for (int32_t y = center_y; y >= 0; --y) {
        const int32_t dy = (center_y - y) * (center_y - y);
        uint8_t *screen_raw = games.screen + y * games.w;
        for (int32_t x = center_x; x >= 0; --x) {
            if (sqrt((center_x - x) * (center_x - x) + dy) > day_night) break;
            screen_raw[x] ^= 0xFF;
        }
    }
}

void drawing_thread() {
    while (running) {
        usleep(32000);

        handler_window();
        handler_keyboard();
        handler_movement();
        handler_enemy();
        handler_death();
        handler_ground();
        handler_moon();
        handler_clouds();
        handler_player();
        handler_score();
        handler_sky();

        draw_scene();
    }
}

int main() {
    if (term_init() == -1) return 1;
    
    printf("\x1b[2J\x1b[H\x1b[?25l");
    
    gamed.day_night = get_time();
    gamed.dn_mask = 0xFF;
    gamed.dn_new = 0;

    drawing_thread();

    term_restore();
    
    printf("\x1b[0m\x1b[?25h\n");
    fflush(stdout);

    system("clear");
    return 0;
}

