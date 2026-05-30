from wonderwords import RandomWord

rw = RandomWord()

def generate_words_with_substring(substring, n, existing_words=None, max_attempts=1000):

    result = []
    attempts = 0
    existing_words = set(existing_words) if existing_words else set()

    while len(result) < n and attempts < max_attempts:
        word = rw.word()
        attempts += 1
        if substring.lower() in word.lower() and word.lower() not in existing_words:
            result.append(word)
            existing_words.add(word.lower())

    if len(result) < n:
        print(f"Warning: Only found {len(result)} words with substring '{substring}' after {attempts} attempts.")
    
    print(f"{result}")

###

if __name__ == "__main__":
    while True:
        user_input = input("enter letters: ")
        num_words = int(input("enter num of words to generate: "))
    
        words = generate_words_with_substring(user_input, num_words)
        print(f"{words}")