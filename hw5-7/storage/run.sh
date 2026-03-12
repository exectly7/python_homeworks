docker build -t db .
docker run -d -p 5432:5432 --name db db