def generate_hash(text, pattern):
    ord_text = [ord(i) for i in text]
    ord_pattern = [ord(i) for i in pattern]

    hash_text = [0]*len(text)
    hash_pattern = sum(ord_pattern)

    for j in range(len(text)-len(pattern) + 1):
        if j == 0:
            hash_text[j] = sum(ord_text[:len(pattern)])
        else:
            hash_text[j] = (hash_text[j - 1] - ord_text[j - 1]) + ord_text[len(pattern) + j - 1]

    return hash_text, hash_pattern

def Rabin_Karp_Matcher(text, pattern):
    text = str(text)
    pattern = str(pattern)

    hash_text, hash_pattern = generate_hash(text, pattern)
    for j in range(len(hash_text)):
        if hash_text[j] == hash_pattern:
            count = 0
            for k in range(len(pattern)):
                if pattern[k] == text[j+k]:
                    count += 1
            if count == len(pattern):
                print("Pattern occurs at index: ", j)
                return j
        else: continue
    return False

Rabin_Karp_Matcher("101110000011010010101101","1011")
Rabin_Karp_Matcher("ABBACCADABBACCEDF","ACCE")

