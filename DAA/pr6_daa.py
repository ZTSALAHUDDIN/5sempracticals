import heapq

class Node:
    def __init__(self, char, freq):
        self.char = char
        self.freq = freq
        self.left = None
        self.right = None
 
    def __lt__(self, other):
        return self.freq < other.freq
  
def build_huffman_tree(char_freq):
    heap = [Node(char, freq) for char, freq in char_freq.items()]
    heapq.heapify(heap)

    while len(heap) > 1:
        left = heapq.heappop(heap)
        right = heapq.heappop(heap)
        merged = Node(None, left.freq + right.freq)
        merged.left = left
        merged.right = right
        heapq.heappush(heap, merged)

    return heap[0]

# Generate Huffman Codes
def generate_codes(root, current_code, codes):
    if root is None:
        return
    if root.char is not None:
        codes[root.char] = current_code
        return
    generate_codes(root.left, current_code + "0", codes)
    generate_codes(root.right, current_code + "1", codes)

# Huffman Encoding
def huffman_encoding(text):
    # Step 1: Frequency dictionary
    freq = {}
    for char in text:
        freq[char] = freq.get(char, 0) + 1

    # Step 2: Build Huffman Tree
    root = build_huffman_tree(freq)

    # Step 3: Generate Huffman Codes
    codes = {}
    generate_codes(root, "", codes)

    # Step 4: Encode the text
    encoded_text = "".join(codes[char] for char in text)

    return encoded_text, codes

if __name__ == "__main__":
    text = "This is the solution of huffman coding"
    encoded_text, codes = huffman_encoding(text)

    print("Original Text:", text)
    print("Huffman Codes:", codes)
    print("Encoded Text:", encoded_text)