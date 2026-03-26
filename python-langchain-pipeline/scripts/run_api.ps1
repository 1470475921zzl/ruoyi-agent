param(
    [string]$Settings = "config/settings.example.yaml",
    [string]$Host = "127.0.0.1",
    [int]$Port = 9001
)

$env:PATH3_SETTINGS_PATH = $Settings
python -m uvicorn app.api.server:create_app --factory --host $Host --port $Port
