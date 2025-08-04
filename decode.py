import wave

def decode_audio(stego_wav, num_chars):
    num_bits = num_chars * 8

    with wave.open(stego_wav, 'rb') as wav:
        frames = bytearray(wav.readframes(wav.getnframes()))

    extracted_bits = [str(frames[i] & 1) for i in range(num_bits)]
    secret_bin = ''.join(extracted_bits)
    secret_data = ''.join(chr(int(secret_bin[i:i+8], 2)) for i in range(0, num_bits, 8))

    return secret_data

if __name__ == "__main__":
    key_length = 64  # Ethereum private key = 64 hex chars
    recovered_key = decode_audio('stego.wav', key_length)
    print("🔓 Recovered key:", recovered_key)