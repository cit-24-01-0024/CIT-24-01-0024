#!/bin/bash

echo "Removing application..."

docker compose down -v --rmi local

echo "Application resources removed."
