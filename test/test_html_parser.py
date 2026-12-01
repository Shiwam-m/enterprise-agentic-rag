from app.Ingestion.loaders.html import parse_html

def test_parse_html_removes_script_and_style(tmp_path):
    html_file = tmp_path / "test.html"

    html_file.write_text(
        """
        <html>
            <head>
                <style>
                    body { color: red; }
                </style>
            </head>

            <body>
                <h1>Hello World</h1>

                <script>
                    console.log("junk");
                </script>

                <p>This is Python.</p>
            </body>
        </html>
        """,
        encoding="utf-8",
    )

    result = parse_html(str(html_file))

    print("\n========== PARSED RESULT ==========")
    print(result)
    print("===================================\n")

    assert "Hello World" in result
    assert "This is Python." in result
    assert "console.log" not in result
    assert "color: red" not in result

