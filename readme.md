### On Arch, before creating the venv, install 
 ```bash
 sudo pacman -S python-pygraphviz graphviz  
```

### sanity check: python should import the distro-provided module
```bash
python -c "import pygraphviz; print('pygraphviz from', pygraphviz.__file__)"
```
### If that prints a path (usually under /usr/lib/python3.13/site-packages/...), you’re good — don’t pip install pygraphviz inside that venv.


1. Create a venv that can see distro packages

```bash
# from your project dir
python -m venv --system-site-packages .venv
source .venv/bin/activate
```

2. Upgrade packaging tools inside the venv

```bash
python -m pip install --upgrade pip setuptools wheel
```

3. Install your Python dependencies (pygraphviz is provided by pacman, don’t pip-install it)

```bash
python -m pip install openai langchain langgraph langchain-openai python-dotenv streamlit ipython
```

4. Sanity-check pygraphviz is the system package

```bash
python -c "import pygraphviz; print('pygraphviz from', pygraphviz.__file__)"
# should print something under /usr/lib/python3.13/site-packages/...
```

5. Quick smoke test (make sure Graphviz rendering works)

```bash
python - <<'PY'
import pygraphviz as pgv
G = pgv.AGraph()
G.add_edge("A","B")
print("nodes:", list(G.nodes()))
G.layout(prog="dot")
G.draw("test.png")
print("wrote test.png")
PY
ls -l test.png
```

6. Produce a requirements file but remove pygraphviz so pip won’t try to build it on other machines:

```bash
python -m pip freeze > requirements.txt
# remove pygraphviz entry (so others won't pip-build it)
sed -i '/pygraphviz/d' requirements.txt
```


That’s the standard, correct Arch approach: let `pacman` manage compiled C-backed Python libs and use `--system-site-packages` venvs for app development. You’re golden — run the smoke test and tell me if `test.png` was created.


