with open('app.js', 'r', encoding='utf-8') as f:
    code = f.read()

# Remove duplicate declaration of g_ontologyGraphChart
code = code.replace("let g_ontologyGraphChart = null;\n\nasync function initOntologyDashboardCharts", "async function initOntologyDashboardCharts")

with open('app.js', 'w', encoding='utf-8') as f:
    f.write(code)

print("Removed duplicate g_ontologyGraphChart declaration.")
