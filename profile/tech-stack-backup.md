# 기술 스택 복구용 백업

2026-12-13 프로필에서 잠시 숨긴 원본입니다. 6개 분야·49개 기술의 순서, 아이콘, 크기를 보존했습니다.

## 복구 방법

저장소를 clone한 뒤 아래 명령을 실행합니다. 로고를 다시 다운로드할 필요가 없습니다.

```shell
python scripts/restore_stack.py
git add README.md
git commit -m "Restore profile Tech Stack"
git push origin main
```

GitHub 웹 편집기만 사용할 때는 아래 백업 블록을 README.md의 `<!-- TECH_STACK:HIDDEN -->` 자리에 붙이고, 이미지 경로 `../assets/stack/`을 `./assets/stack/`으로 바꿉니다. 위쪽 탐색 메뉴에는 `<a href="#tech-stack">Tech Stack</a> ·` 링크를 About Me 다음에 다시 넣습니다.

원본 선택 목록은 [stack.json](stack.json), 아이콘은 [assets/stack](../assets/stack), 생성기는 [build_stack.py](../scripts/build_stack.py)에 남아 있습니다. 통계·사자성어·속담 자동 갱신은 숨긴 상태를 바꾸지 않습니다. 복구 시 옛 README 전체를 덮어쓰면 최신 통계가 사라질 수 있으므로 이 섹션만 복구합니다.

---

<!-- TECH_STACK_BACKUP:START -->
### Tech Stack

<!-- STACK:START -->
#### Languages

<p>
  <img src="../assets/stack/python.svg" width="68" height="71" alt="Python" title="Python" />
  <img src="../assets/stack/c.svg" width="68" height="71" alt="C" title="C" />
  <img src="../assets/stack/cplusplus.svg" width="68" height="71" alt="C++" title="C++" />
  <img src="../assets/stack/csharp.svg" width="68" height="71" alt="C#" title="C#" />
  <img src="../assets/stack/rust.svg" width="68" height="71" alt="Rust" title="Rust" />
</p>

#### LLM & Generative AI

<p>
  <img src="../assets/stack/hugging-face.svg" width="68" height="71" alt="Hugging Face" title="Hugging Face" />
  <img src="../assets/stack/vllm.svg" width="68" height="71" alt="vLLM" title="vLLM" />
  <img src="../assets/stack/langchain.svg" width="68" height="71" alt="LangChain" title="LangChain" />
  <img src="../assets/stack/langgraph.svg" width="68" height="71" alt="LangGraph" title="LangGraph" />
  <img src="../assets/stack/llamaindex.svg" width="68" height="71" alt="LlamaIndex" title="LlamaIndex" />
  <img src="../assets/stack/ollama.svg" width="68" height="71" alt="Ollama" title="Ollama" />
  <img src="../assets/stack/sentence-transformers.svg" width="68" height="71" alt="Sentence Transformers" title="Sentence Transformers" />
</p>

#### Machine Learning, Deep Learning & Computer Vision

<p>
  <img src="../assets/stack/scikit-learn.svg" width="68" height="71" alt="scikit-learn" title="scikit-learn" />
  <img src="../assets/stack/xgboost.svg" width="68" height="71" alt="XGBoost" title="XGBoost" />
  <img src="../assets/stack/lightgbm.svg" width="68" height="71" alt="LightGBM" title="LightGBM" />
  <img src="../assets/stack/catboost.svg" width="68" height="71" alt="CatBoost" title="CatBoost" />
  <img src="../assets/stack/optuna.svg" width="68" height="71" alt="Optuna" title="Optuna" />
  <img src="../assets/stack/pytorch.svg" width="68" height="71" alt="PyTorch" title="PyTorch" />
  <img src="../assets/stack/opencv.svg" width="68" height="71" alt="OpenCV" title="OpenCV" />
  <img src="../assets/stack/cuda.svg" width="68" height="71" alt="CUDA" title="CUDA" />
</p>

#### Data Analysis & Pipelines

<p>
  <img src="../assets/stack/numpy.svg" width="68" height="71" alt="NumPy" title="NumPy" />
  <img src="../assets/stack/pandas.svg" width="68" height="71" alt="pandas" title="pandas" />
  <img src="../assets/stack/jupyter.svg" width="68" height="71" alt="Jupyter" title="Jupyter" />
  <img src="../assets/stack/scipy.svg" width="68" height="71" alt="SciPy" title="SciPy" />
  <img src="../assets/stack/polars.svg" width="68" height="71" alt="Polars" title="Polars" />
  <img src="../assets/stack/apache-spark.svg" width="68" height="71" alt="Apache Spark" title="Apache Spark" />
  <img src="../assets/stack/airflow.svg" width="68" height="71" alt="Airflow" title="Airflow" />
  <img src="../assets/stack/dbt.svg" width="68" height="71" alt="dbt" title="dbt" />
  <img src="../assets/stack/kafka.svg" width="68" height="71" alt="Kafka" title="Kafka" />
</p>

#### Databases, Warehouses & Vector Search

<p>
  <img src="../assets/stack/postgresql.svg" width="68" height="71" alt="PostgreSQL" title="PostgreSQL" />
  <img src="../assets/stack/mysql.svg" width="68" height="71" alt="MySQL" title="MySQL" />
  <img src="../assets/stack/sqlite.svg" width="68" height="71" alt="SQLite" title="SQLite" />
  <img src="../assets/stack/mongodb.svg" width="68" height="71" alt="MongoDB" title="MongoDB" />
  <img src="../assets/stack/bigquery.svg" width="68" height="71" alt="BigQuery" title="BigQuery" />
  <img src="../assets/stack/snowflake.svg" width="68" height="71" alt="Snowflake" title="Snowflake" />
  <img src="../assets/stack/faiss.svg" width="68" height="71" alt="FAISS" title="FAISS" />
  <img src="../assets/stack/qdrant.svg" width="68" height="71" alt="Qdrant" title="Qdrant" />
  <img src="../assets/stack/milvus.svg" width="68" height="71" alt="Milvus" title="Milvus" />
</p>

#### Development, Deployment & Operations

<p>
  <img src="../assets/stack/fastapi.svg" width="68" height="71" alt="FastAPI" title="FastAPI" />
  <img src="../assets/stack/docker.svg" width="68" height="71" alt="Docker" title="Docker" />
  <img src="../assets/stack/git.svg" width="68" height="71" alt="Git" title="Git" />
  <img src="../assets/stack/github-actions.svg" width="68" height="71" alt="GitHub Actions" title="GitHub Actions" />
  <img src="../assets/stack/mlflow.svg" width="68" height="71" alt="MLflow" title="MLflow" />
  <img src="../assets/stack/weights-and-biases.svg" width="68" height="71" alt="Weights &amp; Biases" title="Weights &amp; Biases" />
  <img src="../assets/stack/aws.svg" width="68" height="71" alt="AWS" title="AWS" />
  <img src="../assets/stack/gcp.svg" width="68" height="71" alt="GCP" title="GCP" />
  <img src="../assets/stack/azure.svg" width="68" height="71" alt="Azure" title="Azure" />
  <img src="../assets/stack/linux.svg" width="68" height="71" alt="Linux" title="Linux" />
  <img src="../assets/stack/kubernetes.svg" width="68" height="71" alt="Kubernetes" title="Kubernetes" />
</p>

<!-- STACK:END -->

---

<!-- TECH_STACK_BACKUP:END -->
