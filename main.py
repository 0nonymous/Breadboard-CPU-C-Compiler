import tokenizer
import parser
print(tokenizer.tokenizer("program.c"))
print(parser.parser(tokenizer.tokenizer("program.c")))