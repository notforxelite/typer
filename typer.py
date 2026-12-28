import time
sentence = "the quick brown fox jumps over the lazy dog"
print("type this sentence and press enter:")
print(sentence)
input("press enter to start")

start = time.time()
typed = input("> ")
end = time.time()

print("you typed: ", typed)
print("Time: ", end - start, "seconds")

