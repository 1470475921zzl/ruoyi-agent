from fastapi.routing import APIRoute


def test_create_app_registers_retrieval_search_route():
    from app.api.server import create_app

    app = create_app()

    routes = {route.path for route in app.routes if isinstance(route, APIRoute)}

    assert "/api/retrieval/search" in routes
