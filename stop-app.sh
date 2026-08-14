#!/bin/bash

echo "Stopping application..."

docker compose stop

echo "Application stopped."
echo "Persistent data has been preserved."
