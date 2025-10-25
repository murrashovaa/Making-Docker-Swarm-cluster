#!/bin/bash

DOCKER_HUB_USERNAME="murashovava"

# Сборка версии 1.0
echo "Сборка версии 1.0..."
docker build -t $DOCKER_HUB_USERNAME/pr3:v1.0 .

# Сборка версии 1.1
echo "Сборка версии 1.1..."
docker build -t $DOCKER_HUB_USERNAME/pr3:v1.1 --build-arg APP_VERSION=1.1 .

# Публикация образов
echo "Публикация образов в Docker Hub..."
docker push $DOCKER_HUB_USERNAME/pr3:v1.0
docker push $DOCKER_HUB_USERNAME/pr3:v1.1