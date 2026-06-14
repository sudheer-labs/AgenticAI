py --version

py -m venv .venv
.venv\Scripts\Activate.ps1
py -m pip install --upgrade pip
py -m pip install -r requirements.txt


docker --version
docker ps -a
docker build -t agentic-rag .
docker images
docker run -e GOOGLE_API_KEY=AIzaSyBuKfQY6CqP-mhuOlx_Z5jKpgIpnZ4mcN8 -e 
FILE_SEARCH_STORE_NAME=fileSearchStores/deploymentstore-qmykighyigqu agentic-rag:latest

docker run --env-file .env -p 8000:8000 saisudheerkonduri/agentic-rag:latest
docker run --env-file .env -p 8000:8000 ekta2512/session1-rag:latest
docker run --env-file .env -p 8000:8000 chaaykcv/session1-rag:latest

docker tag agentic-rag sudheer/agentic-rag:latest

docker push saisudheerkonduri/agentic-rag:latest
