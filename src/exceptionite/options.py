DEFAULT_OPTIONS = {
    "options": {
        "editor": "vscode",
        "search_url": "https://www.google.com/search?q=",
        "links": {
            "doc": "https://docs.masonite.dev",
            "repo": "https://github.com/masonitedev/masonite",
        },
        "stack": {"offset": 8, "shorten": True},
        "hide_sensitive_data": True,
    },
    "handlers": {
        "context": True,
        "solutions": {"stackoverflow": False, "possible_solutions": True},
        "recommendations": {"packages_updates": {"list": ["masonite-framework-exceptionite"]}},
    },
}
