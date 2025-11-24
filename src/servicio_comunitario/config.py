from pathlib import Path


root = Path(__file__).parents[2]

auth= root / "auth"
credential = auth/"credentials.json"
token = auth / "token.json"
