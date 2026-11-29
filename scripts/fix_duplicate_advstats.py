with open('app.js', 'r', encoding='utf-8') as f:
    code = f.read()

# Replace duplicate advStats declaration in Chart 5
code = code.replace(
    '// Chart 5: Top 10 Literary Master Authors\n  // ==========================================\n  const advStats = DEFAULT_ADVANCED_STATS;',
    '// Chart 5: Top 10 Literary Master Authors\n  // =========================================='
)

with open('app.js', 'w', encoding='utf-8') as f:
    f.write(code)

print("Removed duplicate advStats declaration in Chart 5.")
