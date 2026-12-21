# How to run
Build the image:
docker build -t exposure-service .
Run the container:
docker run -p 8080:8080 -e PORT=8080 -e DATA_DIR=/data -v $(pwd)/data:/data exposure-service
