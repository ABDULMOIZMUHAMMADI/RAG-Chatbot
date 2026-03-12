Document Question Answering API using FastAPI

Project folder structure:

app/main.py
app/routes.py
app/schemas.py
app/document_loader.py
app/embedding_service.py
app/vector_store.py
app/rag_service.py

main.py start the FastAPI server. In this file the app is created and router from routes.py is included so the API can run.

routes.py have the API endpoints. Two endpoints are made here. /upload-document and /ask-document. Upload endpoint take the file from user and question endpoint take the user question.

schemas.py define the request format using pydantic. Here QuestionRequest model is used so the API know what data is coming from user.

document_loader.py is used to read the file. When user upload a file this file read it and extract the text. It support pdf and txt files. If file is pdf it use PyPDF to read pages and get text. If file is txt then it just read the text from file.

rag_service.py handle some main logic. split_text() function break the document text into small chunks around 400 characters because large text is hard to process. generate_answer() function send the context and question to Gemini model and get the answer.

embedding_service.py create embeddings from text using sentence transformer model all-MiniLM-L6-v2. It convert text into vector form.

vector_store.py handle the ChromaDB database. add_chunks() store the chunks and their embeddings into the database. search_chunks() is used to find the most similar chunks when user ask a question.

System workflow:

First user upload document using /upload-document endpoint in routes.py.

routes.py send the file to extract_text() in document_loader.py so text can be extracted.

Then split_text() from rag_service.py break the text into chunks.

Each chunk is sent to embedding_service.py to create embeddings.

After that add_chunks() in vector_store.py store the chunks and embeddings in ChromaDB.

When user ask question using /ask-document endpoint the question is also converted into embedding using embedding_service.py.

search_chunks() from vector_store.py search the database and return the most similar chunks.

These chunks become the context and this context with question is sent to generate_answer() in rag_service.py.

Gemini model generate the answer and API return the result to the user.

Errors faced during coding:

When running the server first time there was error ModuleNotFoundError for google.generativeai because Gemini library was not installed. So I install google-generativeai with pip and it work.

Another thing pip show warning about protobuf version conflict after installing Gemini library. It say version not match but still project was running so it was ok.

One more error came when calling /ask-document endpoint. It give 500 internal server error and say model gemini-1.5-flash not found for this API version. That mean the model name in code was not correct for the API.
