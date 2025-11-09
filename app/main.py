from fastapi import FastAPI, UploadFile
import tempfile
from app.agent import process_docs

app = FastAPI()

@app.post("/summarize")
async def summarize(files: list[UploadFile]):
    file_paths = []
    for file in files[:5]:
        temp_path = tempfile.NamedTemporaryFile(delete=False)
        temp_path.write(await file.read())
        temp_path.flush()
        file_paths.append(temp_path.name)
    summary = process_docs(file_paths)
    return {"summary": summary, "status": "success"}
