#include <stdbool.h>

static bool valid_age(int age) {
  if (age >= 21) {
    return true;
  }
  return false;
}

int main(void) {
  if (valid_age(25) != true) {
    return 1;
  }
  if (valid_age(20) != false) {
    return 1;
  }
  return 0;
}
