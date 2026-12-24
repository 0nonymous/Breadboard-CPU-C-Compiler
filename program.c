uint8_t apple = 10;
uint8_t banana = 20;
uint8_t sum = apple + banana;
uint8_t difference = banana - apple;
uint8_t chain = apple + banana - 5 + 3;
uint8_t overflow = 250 + 10;
uint8_t underflow = 0 - 1;
uint8_t negative = 10 + -5;
uint8_t double_negative = 10 - -5;
uint8_t associativity = 10 - 5 - 3;

uint8_t counter;
counter = chain + sum - difference;
apple = apple + 1;
banana = apple + counter;