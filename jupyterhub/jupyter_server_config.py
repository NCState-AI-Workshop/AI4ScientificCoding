c.ServerProxy.servers = {
    "vscode": {
        "command": [
            "code-server",
            "--auth",
            "none",
            "--bind-addr",
            "0.0.0.0:{port}",
            "--user-data-dir",
            "/home/jovyan/.local/share/code-server",
            "--extensions-dir",
            "/opt/code-server/extensions",
            "/home/jovyan",
        ],
        "timeout": 30,
        "launcher_entry": {
            "enabled": True,
            "title": "VS Code + Cline",
        },
    },
    "open-webui": {
        "command": ["python3", "/usr/local/bin/open-webui-redirect.py", "{port}"],
        "launcher_entry": {
            "enabled": True,
            "title": "Open WebUI Chat",
        },
        "new_browser_tab": True,
    },
}
