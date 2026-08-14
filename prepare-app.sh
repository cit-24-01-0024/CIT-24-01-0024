#!/bin/bash

echo "Preparing app..."

docker compose build

docker compose create

echo "Application resources prepared successfully."
