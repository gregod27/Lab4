import sys
import math


message1 = input()
message2 = input()
message3 = input()


b1 = bytes.fromhex(message1)
b2 = bytes.fromhex(message2)
b3 = bytes.fromhex(message3)

clear = bytes(x ^ y ^ z for x, y, z in zip(b1, b2, b3))

print(clear.decode("ascii"))
