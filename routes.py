from fastapi import APIRouter, UploadFile, File
from app.document_loader import extract_text
from app.embedding_service import get_embedding
from app.vector_store import add_chunks, search_chunks
from app.schemas import QuestionRequest
from app.rag_service import split_text, generate_answer

router = APIRouter()

@router.post("/upload-document")
async def upload_document(file: UploadFile = File(...)):

    text = extract_text(file)

    chunks = split_text(text)

    embeddings = [get_embedding(chunk) for chunk in chunks]

    add_chunks(chunks, embeddings)

    return {
        "message": "Document uploaded successfully",
        "total_chunks": len(chunks)
    }
@router.post("/ask-document")
async def ask_document(data: QuestionRequest):

    question = data.question

    question_embedding = get_embedding(question)

    chunks = search_chunks(question_embedding)

    context = "\n".join(chunks)

    answer = generate_answer(context, question)

    return {"answer": answer}