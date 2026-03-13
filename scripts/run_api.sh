# scripts/run_api.sh

#!/bin/bash

# Script para ejecutar la API

cd ../src
uvicorn presentation.api.user_controller:router --reload