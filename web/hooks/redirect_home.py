from html import escape
from pathlib import Path


def on_serve(server, **kwargs):
    """Redirect homepage requests before serving an HTML document."""
    app = server.get_app()
    home = server.mount_path

    def redirect_home(environ, start_response):
        if environ["PATH_INFO"] == home:
            start_response(
                "307 Temporary Redirect",
                [("Location", home + "news/"), ("Content-Length", "0")],
            )
            return []
        return app(environ, start_response)

    server.set_app(redirect_home)
    return server


def on_post_build(config):
    """Redirect the site root to the news index after each build."""
    index = Path(config.site_dir) / "index.html"
    language = config.theme["language"]
    title = escape(config.site_name)
    news_label = "新闻动态" if language == "zh" else "News"
    index.write_text(
        f"""<!doctype html>
<html lang="{language}">
<head>
    <meta charset="utf-8">
    <meta http-equiv="refresh" content="0; url=./news/">
    <title>{title}</title>
</head>
<body>
    <noscript><a href="./news/">{news_label}</a></noscript>
</body>
</html>
""",
        encoding="utf-8",
    )
