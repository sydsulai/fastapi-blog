### Commands used

1. ***Commands:***

`uv init fastapi-blog` - Initilize the fastapi-blog directory/python project.

- .gitignore
- .pyproject.toml
- .python-version
- main.py
- uv.lock

`uv venv` - Just creates the Virtual Environment.
`uv add "fastapi[standard]"` - Add FastAPI standard revision to virtual environment.

- Installs ASGI Server
- Installs unicorn
- Installs FAST API CLI
- Installs Jinja2 template

`uv run fastapi dev main.py` - To run the application and use it debug mode[dev]
In prod, use `uv run fastapi main.py`

1. ***Params:***

'''
@api.get("/home", response_class=HTMLResponse, include_in_schema=False, name="home")
'''

- "/home" - Endpoint
- response_class - The response format.
- include_in_schema - Populate it for docs endpoint (/docs)
- name="home" - Function name that can be used in ```url_forr```

1. ***URL FOR:***

'''
href={{ url_for(home)}}
href={{ url_for(static, css/main.css)}}
'''

- home, static = function
- css/main.css = Path of the file

### Reference Docs

- [UV](https://docs.astral.sh/uv/)