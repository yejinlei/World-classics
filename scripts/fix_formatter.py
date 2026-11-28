with open('app.js', 'r', encoding='utf-8') as f:
    text = f.read()

# Fix double async
text = text.replace("async async function", "async function")
text = text.replace("formatter: '{b}\n{c}部'", "formatter: '{b} ({c}部)'")
text = text.replace("formatter: '{b}\\n{c}部'", "formatter: '{b} ({c}部)'")

with open('app.js', 'w', encoding='utf-8') as f:
    f.write(text)

print("Cleaned double async and string formatters.")
