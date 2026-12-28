from main import run
import json
from pathlib import Path

example = json.loads(Path(__file__).with_name("example.json").read_text())
result = run(**example)
assert len(result["boundary"]) == 3
assert not run(example["vertices"],example["faces"]+[[2,0,3]])["boundary"]
assert run(example["vertices"],[[1,1,2]])["rejected"] == [0]
print("Checks passed")
