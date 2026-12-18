#include <inttypes.h>
#include <stdio.h>
#include <string.h>

#include "hardware/adc.h"
#include "hardware/uart.h"
#include "pico/stdlib.h"

enum {
    BUTTON_PIN = 15,
    ADC_PIN = 26,
    TX_PIN = 0,
    PERIOD_MS = 100,
    DEBOUNCE_MS = 20,
    QUEUE_SIZE = 4,
};

typedef struct {
    uint64_t seq, time_ms;
    unsigned adc, marked;
    uint64_t skipped, dropped;
} record_t;

typedef struct {
    bool candidate, stable;
    uint64_t since_ms;
} button_t;

static bool confirmed_press(button_t *button, uint64_t time_ms, bool pressed) {
    if (button->candidate != pressed) {
        button->candidate = pressed;
        button->since_ms = time_ms;
    }
    if (button->stable != pressed && time_ms - button->since_ms >= DEBOUNCE_MS) {
        button->stable = pressed;
        return pressed;
    }
    return false;
}

static int format_record(char *buffer, size_t capacity, const record_t *row) {
    return snprintf(buffer, capacity, "%" PRIu64 ",%" PRIu64 ",%u,%u,%" PRIu64 ",%" PRIu64 "\r\n",
                    row->seq, row->time_ms, row->adc, row->marked, row->skipped, row->dropped);
}

int main(void) {
    gpio_init(BUTTON_PIN);
    gpio_set_dir(BUTTON_PIN, GPIO_IN);
    gpio_pull_up(BUTTON_PIN);
    gpio_init(PICO_DEFAULT_LED_PIN);
    gpio_set_dir(PICO_DEFAULT_LED_PIN, GPIO_OUT);
    adc_init();
    adc_gpio_init(ADC_PIN);
    adc_select_input(0);
    uart_init(uart0, 115200);
    gpio_set_function(TX_PIN, GPIO_FUNC_UART);

    const uint64_t origin_ms = time_us_64() / 1000;
    uint64_t deadline_ms = PERIOD_MS;
    uint64_t seq = 0, skipped = 0, dropped = 0;
    button_t button = {0};
    bool mark_next = false;
    record_t queue[QUEUE_SIZE];
    size_t head = 0, count = 0;
    char message[100] = "seq,time_ms,adc,marked,skipped,dropped\r\n";
    size_t sent = 0, length = strlen(message);

    for (;;) {
        const uint64_t now_ms = time_us_64() / 1000 - origin_ms;
        if (confirmed_press(&button, now_ms, !gpio_get(BUTTON_PIN))) {
            mark_next = true;
        }
        if (now_ms >= deadline_ms) {
            const uint64_t missed = (now_ms - deadline_ms) / PERIOD_MS;
            skipped += missed;
            seq += missed + 1;
            deadline_ms += (missed + 1) * PERIOD_MS;
            if (count == QUEUE_SIZE) {
                ++dropped;
            } else {
                const uint64_t acquired_ms = time_us_64() / 1000 - origin_ms;
                queue[(head + count) % QUEUE_SIZE] = (record_t){
                    seq, acquired_ms, (unsigned)adc_read(), mark_next, skipped, dropped
                };
                ++count;
                mark_next = false;
            }
        }
        gpio_put(PICO_DEFAULT_LED_PIN, button.stable);
        if (sent == length && count != 0) {
            const int written = format_record(message, sizeof message, &queue[head]);
            head = (head + 1) % QUEUE_SIZE;
            --count;
            sent = 0;
            // The buffer fits four maximum-width uint64_t fields, separators and CRLF.
            if (written < 0 || (size_t)written >= sizeof message) {
                ++dropped;
                length = 0;
            } else {
                length = (size_t)written;
            }
        }
        while (sent < length && uart_is_writable(uart0)) {
            uart_putc_raw(uart0, message[sent++]);
        }
        tight_loop_contents();
    }
}
