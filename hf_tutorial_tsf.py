# origignal tutorial: https://huggingface.co/blog/time-series-transformers
# dataset: https://huggingface.co/datasets/Monash-University/monash_tsf/tree/e543736d78a3f54737eb7742247afb261d01c4c5/tourism_monthly

# Bibliotecas requeridas
# pip install -q transformers
# pip install -q datasets
# pip install -q evaluate
# pip install -q accelerate
# pip install -q gluonts ujson


from datasets import load_dataset

# precisa ter uma versão específica do dataset para o tutorial
revision = "e543736d78a3f54737eb7742247afb261d01c4c5"

base_url = (
    "https://huggingface.co/datasets/"
    f"Monash-University/monash_tsf/resolve/{revision}/"
    "tourism_monthly/"
)

dataset = load_dataset(
    "parquet",
    data_files={
        "train": base_url + "monash_tsf-train.parquet",
        "validation": base_url + "monash_tsf-validation.parquet",
        "test": base_url + "monash_tsf-test.parquet",
    },
)

print(dataset)

# Inicia aqui

# Tutorial


# termina aqui
print("end")
