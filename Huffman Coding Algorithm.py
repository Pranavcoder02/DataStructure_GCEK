
import heapq

text = input("Enter a string: ")

# Count character frequency
frequency = {}

for ch in text:
    frequency[ch] = frequency.get(ch, 0) + 1

# Create priority queue
heap = []
counter = 0

for ch, freq in frequency.items():
    heapq.heappush(heap, (freq, counter, ch))
    counter += 1

# Build Huffman Tree
while len(heap) > 1:
    f1, _, left = heapq.heappop(heap)
    f2, _, right = heapq.heappop(heap)

    new_node = (left, right)

    heapq.heappush(heap, (f1 + f2, counter, new_node))
    counter += 1

# Generate Huffman codes
codes = {}

def generate_codes(node, code=""):
    if isinstance(node, str):
        codes[node] = code if code else "0"
        return

    left, right = node
    generate_codes(left, code + "0")
    generate_codes(right, code + "1")


if heap:
    generate_codes(heap[0][2])

print("\nHuffman Codes:")

for ch, code in sorted(codes.items()):
    print(ch, ":", code)

# Encode text
encoded = ""

for ch in text:
    encoded += codes[ch]

print("\nEncoded String:", encoded)
