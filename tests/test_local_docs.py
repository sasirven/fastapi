import inspect

from fastapi.openapi.docs import get_redoc_html, get_swagger_ui_html, swagger_js_urls_default_parameter


def test_strings_in_generated_swagger():
    sig = inspect.signature(get_swagger_ui_html)
    swagger_js_urls = swagger_js_urls_default_parameter
    swagger_css_url = sig.parameters.get("swagger_css_url").default  # type: ignore
    swagger_favicon_url = sig.parameters.get("swagger_favicon_url").default  # type: ignore
    html = get_swagger_ui_html(openapi_url="/docs", title="title")
    body_content = html.body.decode()
    for url in swagger_js_urls:
        assert url in body_content
    assert swagger_css_url in body_content
    assert swagger_favicon_url in body_content


def test_strings_in_custom_swagger():
    swagger_js_url = "swagger_fake_file.js"
    swagger_css_url = "swagger_fake_file.css"
    swagger_favicon_url = "swagger_fake_file.png"
    html = get_swagger_ui_html(
        openapi_url="/docs",
        title="title",
        swagger_js_url=swagger_js_url,
        swagger_css_url=swagger_css_url,
        swagger_favicon_url=swagger_favicon_url,
    )
    body_content = html.body.decode()
    assert swagger_js_url in body_content
    assert swagger_css_url in body_content
    assert swagger_favicon_url in body_content


def test_strings_in_custom_multiple_urls_swagger():
    swagger_js_urls = [
        "swagger_fake_file_1.js",
        "swagger_fake_file_2.js",
        "swagger_fake_file_3.js",
    ]
    openapi_urls = [
        {"name": "v1", "url": "/openapi-v1.json"},
        {"name": "v2", "url": "/openapi-v2.json"},
    ]
    openapi_urls_primary_name = "v1"
    html = get_swagger_ui_html(
        openapi_urls=openapi_urls,
        openapi_urls_primary_name=openapi_urls_primary_name,
        title="title",
        swagger_js_urls=swagger_js_urls,
    )
    body_content = html.body.decode()
    for swagger_js_url in swagger_js_urls:
        assert swagger_js_url in body_content
    for openapi_url in openapi_urls:
        assert openapi_url["url"] in body_content
        assert openapi_url["name"] in body_content
    print(body_content)
    assert f'"urls.primaryName": "{openapi_urls_primary_name}"' in body_content


def test_warning_in_both_openapi_url_and_openapi_urls():
    openapi_url = "/docs"
    openapi_urls = [
        {"name": "v1", "url": "/openapi-v1.json"},
        {"name": "v2", "url": "/openapi-v2.json"},
    ]
    import pytest
    from fastapi.openapi.docs import get_swagger_ui_html

    with pytest.warns(UserWarning):
        get_swagger_ui_html(openapi_url=openapi_url, openapi_urls=openapi_urls, title="Docs")


def test_warning_in_both_swagger_js_url_and_swagger_js_urls():
    swagger_js_url = "swagger_fake_file.js"
    swagger_js_urls = [
        "swagger_fake_file_1.js",
        "swagger_fake_file_2.js",
    ]
    import pytest
    from fastapi.openapi.docs import get_swagger_ui_html

    with pytest.warns(UserWarning):
        get_swagger_ui_html(
            openapi_url="/docs",
            title="Docs",
            swagger_js_url=swagger_js_url,
            swagger_js_urls=swagger_js_urls,
        )

def test_strings_in_generated_redoc():
    sig = inspect.signature(get_redoc_html)
    redoc_js_url = sig.parameters.get("redoc_js_url").default  # type: ignore
    redoc_favicon_url = sig.parameters.get("redoc_favicon_url").default  # type: ignore
    html = get_redoc_html(openapi_url="/docs", title="title")
    body_content = html.body.decode()
    assert redoc_js_url in body_content
    assert redoc_favicon_url in body_content


def test_strings_in_custom_redoc():
    redoc_js_url = "fake_redoc_file.js"
    redoc_favicon_url = "fake_redoc_file.png"
    html = get_redoc_html(
        openapi_url="/docs",
        title="title",
        redoc_js_url=redoc_js_url,
        redoc_favicon_url=redoc_favicon_url,
    )
    body_content = html.body.decode()
    assert redoc_js_url in body_content
    assert redoc_favicon_url in body_content


def test_google_fonts_in_generated_redoc():
    body_with_google_fonts = get_redoc_html(
        openapi_url="/docs", title="title"
    ).body.decode()
    assert "fonts.googleapis.com" in body_with_google_fonts
    body_without_google_fonts = get_redoc_html(
        openapi_url="/docs", title="title", with_google_fonts=False
    ).body.decode()
    assert "fonts.googleapis.com" not in body_without_google_fonts
