# mesh-sentry

Check triangle meshes for holes and inconsistent winding.

Supply indexed triangles using zero-based vertex indices. The report lists boundary and non-manifold edges plus repeated or zero-area faces. It does not test self-intersection.

## Try the example

Run with Python 3.10+ from this directory. Only the standard library is required.

```sh
python main.py
python test.py
```

Copy [example.json](example.json) to `input.json`, edit the values and run `python main.py input.json`. The command prints JSON to standard output. To use it in another script, import `run` from `main` and pass the input fields as keyword arguments.

## Example output

```json
{
  "rejected": [],
  "boundary": [
    [
      0,
      2
    ],
    [
      0,
      3
    ],
    [
      2,
      3
    ]
  ],
  "nonmanifold": [],
  "flipped_pairs": []
}
```
