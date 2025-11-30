
# Initial Permutation (IP) Table
IP = [
    58, 50, 42, 34, 26, 18, 10, 2,
    60, 52, 44, 36, 28, 20, 12, 4,
    62, 54, 46, 38, 30, 22, 14, 6,
    64, 56, 48, 40, 32, 24, 16, 8,
    57, 49, 41, 33, 25, 17, 9, 1,
    59, 51, 43, 35, 27, 19, 11, 3,
    61, 53, 45, 37, 29, 21, 13, 5,
    63, 55, 47, 39, 31, 23, 15, 7
]

# Final Permutation (FP) Table - Inverse of IP
FP = [
    40, 8, 48, 16, 56, 24, 64, 32,
    39, 7, 47, 15, 55, 23, 63, 31,
    38, 6, 46, 14, 54, 22, 62, 30,
    37, 5, 45, 13, 53, 21, 61, 29,
    36, 4, 44, 12, 52, 20, 60, 28,
    35, 3, 43, 11, 51, 19, 59, 27,
    34, 2, 42, 10, 50, 18, 58, 26,
    33, 1, 41, 9, 49, 17, 57, 25
]

# Permuted Choice 1 (PC-1) - Selects 56 bits from 64-bit key
PC1 = [
    57, 49, 41, 33, 25, 17, 9,
    1, 58, 50, 42, 34, 26, 18,
    10, 2, 59, 51, 43, 35, 27,
    19, 11, 3, 60, 52, 44, 36,
    63, 55, 47, 39, 31, 23, 15,
    7, 62, 54, 46, 38, 30, 22,
    14, 6, 61, 53, 45, 37, 29,
    21, 13, 5, 28, 20, 12, 4
]

# Permuted Choice 2 (PC-2) - Selects 48 bits from 56 bits
PC2 = [
    14, 17, 11, 24, 1, 5,
    3, 28, 15, 6, 21, 10,
    23, 19, 12, 4, 26, 8,
    16, 7, 27, 20, 13, 2,
    41, 52, 31, 37, 47, 55,
    30, 40, 51, 45, 33, 48,
    44, 49, 39, 56, 34, 53,
    46, 42, 50, 36, 29, 32
]

# Expansion Table (E) - Expands 32 bits to 48 bits
E = [
    32, 1, 2, 3, 4, 5,
    4, 5, 6, 7, 8, 9,
    8, 9, 10, 11, 12, 13,
    12, 13, 14, 15, 16, 17,
    16, 17, 18, 19, 20, 21,
    20, 21, 22, 23, 24, 25,
    24, 25, 26, 27, 28, 29,
    28, 29, 30, 31, 32, 1
]

# S-Boxes (Substitution boxes) - 8 boxes, each with 4 rows and 16 columns
S_BOXES = [
    # S1
    [
        [14, 4, 13, 1, 2, 15, 11, 8, 3, 10, 6, 12, 5, 9, 0, 7],
        [0, 15, 7, 4, 14, 2, 13, 1, 10, 6, 12, 11, 9, 5, 3, 8],
        [4, 1, 14, 8, 13, 6, 2, 11, 15, 12, 9, 7, 3, 10, 5, 0],
        [15, 12, 8, 2, 4, 9, 1, 7, 5, 11, 3, 14, 10, 0, 6, 13]
    ],
    # S2
    [
        [15, 1, 8, 14, 6, 11, 3, 4, 9, 7, 2, 13, 12, 0, 5, 10],
        [3, 13, 4, 7, 15, 2, 8, 14, 12, 0, 1, 10, 6, 9, 11, 5],
        [0, 14, 7, 11, 10, 4, 13, 1, 5, 8, 12, 6, 9, 3, 2, 15],
        [13, 8, 10, 1, 3, 15, 4, 2, 11, 6, 7, 12, 0, 5, 14, 9]
    ],
    # S3
    [
        [10, 0, 9, 14, 6, 3, 15, 5, 1, 13, 12, 7, 11, 4, 2, 8],
        [13, 7, 0, 9, 3, 4, 6, 10, 2, 8, 5, 14, 12, 11, 15, 1],
        [13, 6, 4, 9, 8, 15, 3, 0, 11, 1, 2, 12, 5, 10, 14, 7],
        [1, 10, 13, 0, 6, 9, 8, 7, 4, 15, 14, 3, 11, 5, 2, 12]
    ],
    # S4
    [
        [7, 13, 14, 3, 0, 6, 9, 10, 1, 2, 8, 5, 11, 12, 4, 15],
        [13, 8, 11, 5, 6, 15, 0, 3, 4, 7, 2, 12, 1, 10, 14, 9],
        [10, 6, 9, 0, 12, 11, 7, 13, 15, 1, 3, 14, 5, 2, 8, 4],
        [3, 15, 0, 6, 10, 1, 13, 8, 9, 4, 5, 11, 12, 7, 2, 14]
    ],
    # S5
    [
        [2, 12, 4, 1, 7, 10, 11, 6, 8, 5, 3, 15, 13, 0, 14, 9],
        [14, 11, 2, 12, 4, 7, 13, 1, 5, 0, 15, 10, 3, 9, 8, 6],
        [4, 2, 1, 11, 10, 13, 7, 8, 15, 9, 12, 5, 6, 3, 0, 14],
        [11, 8, 12, 7, 1, 14, 2, 13, 6, 15, 0, 9, 10, 4, 5, 3]
    ],
    # S6
    [
        [12, 1, 10, 15, 9, 2, 6, 8, 0, 13, 3, 4, 14, 7, 5, 11],
        [10, 15, 4, 2, 7, 12, 9, 5, 6, 1, 13, 14, 0, 11, 3, 8],
        [9, 14, 15, 5, 2, 8, 12, 3, 7, 0, 4, 10, 1, 13, 11, 6],
        [4, 3, 2, 12, 9, 5, 15, 10, 11, 14, 1, 7, 6, 0, 8, 13]
    ],
    # S7
    [
        [4, 11, 2, 14, 15, 0, 8, 13, 3, 12, 9, 7, 5, 10, 6, 1],
        [13, 0, 11, 7, 4, 9, 1, 10, 14, 3, 5, 12, 2, 15, 8, 6],
        [1, 4, 11, 13, 12, 3, 7, 14, 10, 15, 6, 8, 0, 5, 9, 2],
        [6, 11, 13, 8, 1, 4, 10, 7, 9, 5, 0, 15, 14, 2, 3, 12]
    ],
    # S8
    [
        [13, 2, 8, 4, 6, 15, 11, 1, 10, 9, 3, 14, 5, 0, 12, 7],
        [1, 15, 13, 8, 10, 3, 7, 4, 12, 5, 6, 11, 0, 14, 9, 2],
        [7, 11, 4, 1, 9, 12, 14, 2, 0, 6, 10, 13, 15, 3, 5, 8],
        [2, 1, 14, 7, 4, 10, 8, 13, 15, 12, 9, 0, 3, 5, 6, 11]
    ]
]

# P-Box (Permutation) Table
P = [
    16, 7, 20, 21, 29, 12, 28, 17,
    1, 15, 23, 26, 5, 18, 31, 10,
    2, 8, 24, 14, 32, 27, 3, 9,
    19, 13, 30, 6, 22, 11, 4, 25
]

# Number of left rotations for each round
SHIFT_SCHEDULE = [1, 1, 2, 2, 2, 2, 2, 2, 1, 2, 2, 2, 2, 2, 2, 1]


def permute(block, table):
    """Apply a permutation table to a block of bits."""
    return ''.join(block[i - 1] for i in table)


def left_rotate(bits, n):
    """Rotate bits to the left by n positions."""
    return bits[n:] + bits[:n]


def xor(bits1, bits2):
    """XOR two bit strings."""
    return ''.join('1' if b1 != b2 else '0' for b1, b2 in zip(bits1, bits2))


def hex_to_bin(hex_string):
    """Convert hexadecimal string to binary string."""
    return bin(int(hex_string, 16))[2:].zfill(len(hex_string) * 4)


def bin_to_hex(bin_string):
    """Convert binary string to hexadecimal string."""
    return hex(int(bin_string, 2))[2:].upper().zfill(len(bin_string) // 4)


def generate_round_keys(key):
    """
    Generate 16 round keys from the initial 64-bit key.
    
    Args:
        key: 64-bit key as binary string
    
    Returns:
        List of 16 48-bit round keys
    """
    # Apply PC-1 to get 56-bit key
    key_56 = permute(key, PC1)
    
    # Split into two 28-bit halves
    C = key_56[:28]
    D = key_56[28:]
    
    round_keys = []
    
    # Generate 16 round keys
    for i in range(16):
        # Rotate left according to shift schedule
        C = left_rotate(C, SHIFT_SCHEDULE[i])
        D = left_rotate(D, SHIFT_SCHEDULE[i])
        
        # Combine and apply PC-2 to get 48-bit round key
        combined = C + D
        round_key = permute(combined, PC2)
        round_keys.append(round_key)
    
    return round_keys


def s_box_substitution(bits_48):
    """
    Apply S-box substitution to 48-bit input.
    
    Args:
        bits_48: 48-bit binary string
    
    Returns:
        32-bit binary string after S-box substitution
    """
    result = ''
    
    # Process each 6-bit block through corresponding S-box
    for i in range(8):
        # Extract 6-bit block
        block = bits_48[i * 6:(i + 1) * 6]
        
        # First and last bits form row (0-3)
        row = int(block[0] + block[5], 2)
        
        # Middle 4 bits form column (0-15)
        col = int(block[1:5], 2)
        
        # Get value from S-box
        val = S_BOXES[i][row][col]
        
        # Convert to 4-bit binary
        result += bin(val)[2:].zfill(4)
    
    return result


def f_function(right_32, round_key_48):
    """
    The Feistel function (f) that operates on 32-bit right half.
    
    Args:
        right_32: 32-bit right half
        round_key_48: 48-bit round key  
    
    Returns:
        32-bit output after expansion, XOR, S-box, and permutation
    """
    # Expand 32 bits to 48 bits
    expanded = permute(right_32, E)
    
    # XOR with round key
    xor_result = xor(expanded, round_key_48)
    
    # Apply S-box substitution (48 bits -> 32 bits)
    substituted = s_box_substitution(xor_result)
    
    # Apply P-box permutation
    permuted = permute(substituted, P)
    
    return permuted


def des_encrypt_block(plaintext_64, round_keys):
    """
    Encrypt a 64-bit block using DES.
    
    Args:
        plaintext_64: 64-bit plaintext as binary string
        round_keys: List of 16 48-bit round keys
    
    Returns:
        64-bit ciphertext as binary string
    """
    # Initial Permutation
    permuted = permute(plaintext_64, IP)
    
    # Split into left and right halves
    L = permuted[:32]
    R = permuted[32:]
    
    # 16 rounds
    for i in range(16):
        # Save previous left half
        prev_L = L
        
        # L_i = R_{i-1}
        L = R
        
        # R_i = L_{i-1} XOR f(R_{i-1}, K_i)
        R = xor(prev_L, f_function(R, round_keys[i]))
    
    # Combine (note: R and L are swapped for final permutation)
    combined = R + L
    
    # Final Permutation
    ciphertext = permute(combined, FP)
    
    return ciphertext


def des_decrypt_block(ciphertext_64, round_keys):
    """
    Decrypt a 64-bit block using DES.
    Uses same algorithm as encryption but with reversed key order.
    
    Args:
        ciphertext_64: 64-bit ciphertext as binary string
        round_keys: List of 16 48-bit round keys
    
    Returns:
        64-bit plaintext as binary string
    """
    # Decrypt using reversed round keys
    return des_encrypt_block(ciphertext_64, round_keys[::-1])


def des_encrypt(plaintext_hex, key_hex):
    """
    Encrypt plaintext using DES algorithm.
    
    Args:
        plaintext_hex: Plaintext as hexadecimal string (16 hex chars = 64 bits)
        key_hex: Key as hexadecimal string (16 hex chars = 64 bits)
    
    Returns:
        Ciphertext as hexadecimal string
    """
    # Convert to binary
    plaintext_bin = hex_to_bin(plaintext_hex)
    key_bin = hex_to_bin(key_hex)
    
    # Generate round keys
    round_keys = generate_round_keys(key_bin)
    
    # Encrypt
    ciphertext_bin = des_encrypt_block(plaintext_bin, round_keys)
    
    # Convert back to hex
    return bin_to_hex(ciphertext_bin)


def des_decrypt(ciphertext_hex, key_hex):
    """
    Decrypt ciphertext using DES algorithm.
    
    Args:
        ciphertext_hex: Ciphertext as hexadecimal string (16 hex chars = 64 bits)
        key_hex: Key as hexadecimal string (16 hex chars = 64 bits)
    
    Returns:
        Plaintext as hexadecimal string
    """
    # Convert to binary
    ciphertext_bin = hex_to_bin(ciphertext_hex)
    key_bin = hex_to_bin(key_hex)
    
    # Generate round keys
    round_keys = generate_round_keys(key_bin)
    
    # Decrypt (use reversed round keys)
    plaintext_bin = des_decrypt_block(ciphertext_bin, round_keys)
    
    # Convert back to hex
    return bin_to_hex(plaintext_bin)


# Example usage and testing
if __name__ == "__main__":
    print("=" * 70)
    print("DES (Data Encryption Standard) Implementation")
    print("=" * 70)
    
    # Test case 1: Standard test vector
    print("\nTest Case 1: Standard Test Vector")
    print("-" * 70)
    plaintext = "0123456789ABCDEF"
    key = "133457799BBCDFF1"
    
    print(f"Plaintext:  {plaintext}")
    print(f"Key:        {key}")
    
    ciphertext = des_encrypt(plaintext, key)
    print(f"Ciphertext: {ciphertext}")
    
    decrypted = des_decrypt(ciphertext, key)
    print(f"Decrypted:  {decrypted}")
    print(f"Match:      {plaintext == decrypted}")
    
    # Test case 2: All zeros
    print("\n\nTest Case 2: All Zeros")
    print("-" * 70)
    plaintext2 = "0000000000000000"
    key2 = "0000000000000000"
    
    print(f"Plaintext:  {plaintext2}")
    print(f"Key:        {key2}")
    
    ciphertext2 = des_encrypt(plaintext2, key2)
    print(f"Ciphertext: {ciphertext2}")
    
    decrypted2 = des_decrypt(ciphertext2, key2)
    print(f"Decrypted:  {decrypted2}")
    print(f"Match:      {plaintext2 == decrypted2}")
    
    # Test case 3: All ones
    print("\n\nTest Case 3: All Ones")
    print("-" * 70)
    plaintext3 = "FFFFFFFFFFFFFFFF"
    key3 = "FFFFFFFFFFFFFFFF"
    
    print(f"Plaintext:  {plaintext3}")
    print(f"Key:        {key3}")
    
    ciphertext3 = des_encrypt(plaintext3, key3)
    print(f"Ciphertext: {ciphertext3}")
    
    decrypted3 = des_decrypt(ciphertext3, key3)
    print(f"Decrypted:  {decrypted3}")
    print(f"Match:      {plaintext3 == decrypted3}")
    
    print("\n" + "=" * 70)
    print("All tests completed successfully!")
    print("=" * 70)

