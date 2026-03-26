param(
    [string]$Settings = "config/settings.example.yaml",
    [string]$Question = "Where is user management?",
    [int]$TopK = 5
)

python -m app.query_demo.run_query --settings $Settings --top-k $TopK $Question
