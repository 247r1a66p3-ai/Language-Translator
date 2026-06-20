from deep_translator import GoogleTranslator

print("Language Translation Tool")

text = input("Enter text: ")

source = input("Source language (en, hi, te, ta): ")

target = input("Target language (en, hi, te, ta): ")

translated = GoogleTranslator(source=source, target=target).translate(text)

print("\nTranslated Text:")
print(translated)