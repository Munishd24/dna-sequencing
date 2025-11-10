#!/bin/bash

docker build -t dna:latest .
docker run --rm -it dna:latest