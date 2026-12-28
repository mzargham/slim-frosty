FROM python:3.6.15-slim-buster@sha256:e10aa83604948c6d8d9f72a9a20193d84bb2dbe550b725eb5208387117fde065

RUN useradd --create-home visitor
WORKDIR /exhibit
COPY exhibit/requirements.txt .
RUN pip install --no-cache-dir --no-deps -r requirements.txt

COPY slim-frosty.ipynb exhibit/ ./
# the training texts are not in this repository: fetch them by content hash
RUN python fetch_texts.py
RUN mkdir /retrained && chown -R visitor /exhibit /retrained
USER visitor
ENV LANG=C.UTF-8 TF_CPP_MIN_LOG_LEVEL=3 PYTHONWARNINGS=ignore

EXPOSE 8888
CMD ["jupyter", "notebook", "--ip=0.0.0.0", "--no-browser", "--NotebookApp.token=slimfrosty"]
