import wave

def encode_audio(input_wav, output_wav, secret_data):
    secret_bin = ''.join(format(ord(c), '08b') for c in secret_data)
    secret_len = len(secret_bin)

    with wave.open(input_wav, 'rb') as wav:
        params = wav.getparams()
        frames = bytearray(wav.readframes(wav.getnframes()))

    if secret_len > len(frames):
        raise ValueError("Audio file too small to hold the data.")

    for i in range(secret_len):
        frames[i] = (frames[i] & 0b11111110) | int(secret_bin[i])

    with wave.open(output_wav, 'wb') as out_wav:
        out_wav.setparams(params)
        out_wav.writeframes(frames)

    print(f"✅ Secret data embedded into '{output_wav}'")



if __name__ == "__main__":
    private_key = '6b8d2b9207edc21a4dce8a82bb3f4789eea7f3f22fd1d3bd629a2a9dfad75c17'
    encode_audio('bird.wav', 'stego.wav', private_key)

   
