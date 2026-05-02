#step 1: creating tokens
with open ("Generative AI in Higher Education_26_04_18_13_22_00.pdf", "rb") as f:
    raw_text = f.read() #raw text is entire content python read from this book

print("Total no. of char:", len(raw_text))
print(raw_text[:999]) #print first 1000 characters

