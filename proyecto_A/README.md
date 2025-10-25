# 🧩 proyecto_A

## 📘 Descripción general
Actividad para practicar la creación y manejo de entornos virtuales en Python, la instalación de paquetes, y la organización de proyectos. 

---

## ⚙️ Versión de Python utilizada
<code> 3.13.7 </code>

---

## 📁 Estructura del proyecto
<code> Estructura de carpetas y archivos </code>
```bash
proyecto_A
├── capturas
│   ├── activar_entorno_virtual.png
│   ├── crear_entorno_virtual.png
│   ├── descargar_jupyter.png
│   ├── ejecucion_argoritmo_a.png
│   ├── ejecucion_notebook.png
│   └── estructura.png
├── .gitignore
├── README.md
├── requirements.txt
├── src
│   ├── algoritmo_a.py
│   └── notebook.ipynb
└── venv_1 ## (carpeta descartada por el .gitignore)
    ├── bin
    ├── etc
    ├── include
    ├── .ipynb_checkpoints
    ├── lib
    ├── lib64 -> lib
    ├── pyvenv.cfg
    └── share

11 directories, 13 files

````
---

## 🧠 Actividad desarrollada

### 📍 1. Creación y activación del entorno virtual

```bash
# comandos utilizados

pyhon -m venv venv_1  ## (crear entorno virtual)
source venv_1/bin/activate  ## (activar el entorno virtual)
```

📸
![Creación del entorno virtual](./capturas/crear_entorno_virtual.png)
![Creación del entorno virtual](./capturas/activar_entorno_virtual.png)

---

### 📦 3. Instalación de paquetes requeridos

```bash
# comando utilizado

pip install jupyterlab  ## (instalar jupyterlab)
```

📸
![Instalación de paquetes](./capturas/descargar_jupyter.png)

---

### 🧮 4. Ejecución de scripts y notebooks

<code> src/algoritmo_a.py </code>

``` bash
# comando ejecución

python algoritmo_a.py
```


📸
![Ejecución de scripts](./capturas/ejecucion_argoritmo_a.png)

---

<code> notebook-ipynb </code>

![Ejecución de notebook](./capturas/ejecucion_notebook.png)

---

## 📋 Contenido del archivo `requirements.txt`

<details>

<summary style="color: yellow; font-size: 1.1rem; hover: cursor; cursor: pointer;">Ver contenido</summary>

```txt
anyio==4.11.0
argon2-cffi==25.1.0
argon2-cffi-bindings==25.1.0
arrow==1.4.0
asttokens==3.0.0
async-lru==2.0.5
attrs==25.4.0
babel==2.17.0
beautifulsoup4==4.14.2
bleach==6.2.0
certifi==2025.10.5
cffi==2.0.0
charset-normalizer==3.4.4
comm==0.2.3
debugpy==1.8.17
decorator==5.2.1
defusedxml==0.7.1
executing==2.2.1
fastjsonschema==2.21.2
fqdn==1.5.1
h11==0.16.0
httpcore==1.0.9
httpx==0.28.1
idna==3.11
ipykernel==7.0.1
ipython==9.6.0
ipython_pygments_lexers==1.1.1
isoduration==20.11.0
jedi==0.19.2
Jinja2==3.1.6
json5==0.12.1
jsonpointer==3.0.0
jsonschema==4.25.1
jsonschema-specifications==2025.9.1
jupyter-events==0.12.0
jupyter-lsp==2.3.0
jupyter_client==8.6.3
jupyter_core==5.9.1
jupyter_server==2.17.0
jupyter_server_terminals==0.5.3
jupyterlab==4.4.10
jupyterlab_pygments==0.3.0
jupyterlab_server==2.28.0
lark==1.3.0
MarkupSafe==3.0.3
matplotlib-inline==0.2.1
mistune==3.1.4
nbclient==0.10.2
nbconvert==7.16.6
nbformat==5.10.4
nest-asyncio==1.6.0
notebook_shim==0.2.4
packaging==25.0
pandocfilters==1.5.1
parso==0.8.5
pexpect==4.9.0
platformdirs==4.5.0
prometheus_client==0.23.1
prompt_toolkit==3.0.52
psutil==7.1.2
ptyprocess==0.7.0
pure_eval==0.2.3
pycparser==2.23
Pygments==2.19.2
python-dateutil==2.9.0.post0
python-json-logger==4.0.0
PyYAML==6.0.3
pyzmq==27.1.0
referencing==0.37.0
requests==2.32.5
rfc3339-validator==0.1.4
rfc3986-validator==0.1.1
rfc3987-syntax==1.1.0
rpds-py==0.28.0
Send2Trash==1.8.3
setuptools==80.9.0
six==1.17.0
sniffio==1.3.1
soupsieve==2.8
stack-data==0.6.3
terminado==0.18.1
tinycss2==1.4.0
tornado==6.5.2
traitlets==5.14.3
typing_extensions==4.15.0
tzdata==2025.2
uri-template==1.3.0
urllib3==2.5.0
wcwidth==0.2.14
webcolors==24.11.1
webencodings==0.5.1
websocket-client==1.9.0

```
</details>

---

## 🗂️ Estructura final visible del proyecto en la terminal Terminal

📸
![Estructura del proyecto](./capturas/estructura.png)

---

## 🧑‍💻 Autor

**Nombre: Hugo Andres Mancera Perez**

**Programa: ADSO**

**Centro de Formación: CBA**
