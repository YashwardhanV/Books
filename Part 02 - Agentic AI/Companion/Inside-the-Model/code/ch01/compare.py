import tiktoken

enc = tiktoken.get_encoding("cl100k_base")
for s in (
    "The file is open.",
    "फ़ाइल खुली है।",
    "if fd == 0:\n    return -1",
    "1234567890",
):
    ids = enc.encode_ordinary(s)
    print(len(s.encode()), len(ids), repr(s))
    assert enc.decode(ids) == s
print(enc.decode_tokens_bytes(enc.encode("1234567890")))
