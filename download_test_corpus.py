import zipfile
from huggingface_hub import hf_hub_download
from pathlib import Path
TEST_CORPUS_FOLDER_PATH = Path("/Users/wentaoni/DevDocs-RAG/test_corpus")
TEST_QUESTIONS_PATH = Path("/Users/wentaoni/DevDocs-RAG/test_questions")
if not TEST_CORPUS_FOLDER_PATH.exists():
    zip_path = hf_hub_download(
        repo_id="nvidia/TechQA-RAG-Eval",
        filename="corpus.zip",
        repo_type="dataset",
        local_dir="./download"
    )


    with zipfile.ZipFile(zip_path, "r") as zip_ref:
        zip_ref.extractall("./test_corpus")

else:
    print("The zip file already exists, skipping...")

if not TEST_QUESTIONS_PATH.exists():
    hf_hub_download(
        repo_id="nvidia/TechQA-RAG-Eval",
        filename="train.json",
        repo_type="dataset",
        local_dir="./test_questions"
    )

print("Download and extraction complete.")