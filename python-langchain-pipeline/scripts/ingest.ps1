param(
    [string]$Settings = "config/settings.example.yaml"
)

python -m app.ingest --settings $Settings
