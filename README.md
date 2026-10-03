# Env Template Check

Compare the keys declared in a dotenv template with a local environment file. The output lists missing and additional key names. Values stay out of the output.

## Run

Requires Python 3.9 or later.

    python3 check_env.py .env.example .env.local

The checker recognizes single-line assignments, including the optional export prefix. An empty assignment counts as a present key. Exit code 1 means a template key is absent. Exit code 2 means a file could not be read.
