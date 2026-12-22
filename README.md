# MindsDB with uploaded models

A modified copy of MindsDB 25.12.0 that trains and serves uploaded Python models (BYOM) through SQL.

[![Python](https://img.shields.io/badge/Python-3.10-3776AB?logo=python&logoColor=white)](https://www.python.org/)

**This software is modified.** [MindsDB](https://github.com/mindsdb/engine) removed its machine learning handlers after version 25.12.0. This copy stays on that version, keeps ten handlers and pins its Python packages. MindsDB, Inc. does not maintain it.

## Install

The setup needs Linux, Git and [uv](https://docs.astral.sh/uv/getting-started/installation/). uv downloads Python 3.10 when the system has none.

```sh
git clone https://github.com/AutoMindML/mindsdb.git
cd mindsdb
uv venv --python 3.10
uv pip install -r requirements/linux-py310.lock
uv pip install --no-deps .
```

The lock file holds the packages of all kept handlers and TPOT 0.12.2.

## Usage

Start the server from the repo root:

```sh
.venv/bin/python -m mindsdb --no_studio
```

`--no_studio` starts the server without the web interface, which is a separate download. The HTTP API listens on `127.0.0.1:47334`, and the MySQL API listens on `127.0.0.1:47335`.

The next example trains a model from an uploaded Python class. Run it in a second terminal, from a directory of your choice.

1. Create the data and the model code:

   ```sh
   printf 'size,price\n1,10\n2,20\n3,30\n' > homes.csv
   cat > model.py <<'PY'
   class RatioModel:
       def train(self, df, target_col, args=None):
           self.target_col = target_col
           self.ratio = df[target_col].sum() / df["size"].sum()

       def predict(self, df, args=None):
           return (df[["size"]] * self.ratio).rename(columns={"size": self.target_col})
   PY
   touch requirements.txt
   ```

2. Upload the data as a table and the class as an engine:

   ```sh
   curl -X PUT http://127.0.0.1:47334/api/files/homes -F file=@homes.csv
   curl -X PUT http://127.0.0.1:47334/api/handlers/byom/ratio -F code=@model.py -F modules=@requirements.txt -F type=inhouse
   ```

3. Train a model:

   ```sh
   curl http://127.0.0.1:47334/api/sql/query -H 'Content-Type: application/json' \
     -d '{"query": "CREATE MODEL home_price FROM files (SELECT * FROM homes) PREDICT price USING engine = '"'ratio'"', join_learn_process = true"}'
   ```

4. Predict a value:

   ```sh
   curl http://127.0.0.1:47334/api/sql/query -H 'Content-Type: application/json' \
     -d '{"query": "SELECT price FROM home_price WHERE size = 5"}'
   ```

The upload type `inhouse` runs the class in the environment of the server. The type `venv` creates a separate environment with the packages of `requirements.txt`, and needs network access.

An uploaded class runs with the rights of the server. Upload only code that you trust.

The [documentation of MindsDB 25.12.0](https://github.com/mindsdb/engine/tree/v25.12.0/docs) describes the SQL statements. It also covers handlers that this copy does not have.

## Handlers

| Use | Handlers |
| --- | --- |
| Data sources | `file`, `mssql`, `postgres`, `web` |
| Vector store | `chromadb` |
| Model engines | `byom`, `openai`, `litellm`, `langchain_embedding` |
| Tests | `dummy_data` |

## Configuration

| Environment variable | Effect |
| --- | --- |
| `MINDSDB_STORAGE_DIR` | The directory for data and models. The default on Linux is `~/.local/share/mindsdb/var`. |
| `MINDSDB_USERNAME`, `MINDSDB_PASSWORD` | Set both to require a login for the HTTP API. The API has no login by default. |
| `MINDSDB_CONFIG_PATH` | The path of a JSON configuration file. The argument `--config` does the same. |

## License

The server is under the Elastic License 2.0, and `mindsdb/integrations/` is under the MIT License. Copyright MindsDB, Inc. See [LICENSE](LICENSE). The Elastic License does not let you offer the software to others as a hosted or managed service.
