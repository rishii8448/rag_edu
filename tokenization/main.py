import tiktoken 
enc =tiktoken.encoding_for_model("gpt-4o")

text="my name is rish"
tokens=enc.encode(text)
print("tokens",tokens)
