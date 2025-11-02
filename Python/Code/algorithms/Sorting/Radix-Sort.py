from generator import generate

def radix_sort_LSB(lst, max_bits):
    if not lst:
        return lst

    # Now you know all numbers need 'max_bits' bits
    for bit_pos in range(max_bits):
        buckets = [[], []]
        for num in lst:
            bit = (num >> bit_pos) & 1
            buckets[bit].append(num)
        lst = buckets[0] + buckets[1]

    return lst

lst = generate(10, 20, 1, 100)
bits = max(num.bit_length() for num in lst)  # Find max length

print(lst)
print(radix_sort_LSB(lst, bits))
