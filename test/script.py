from pathlib import Path

current_dir = Path.cwd()
# print(current_dir)
current_file =Path(__file__).name
# print(current_file)

for file_path in current_dir.iterdir():
    if file_path.name == current_file:
        continue
    print(f"  - {file_path.name}")
    if file_path.is_file():
        content = file_path.read_text(encoding='utf-8')
        print(f" - Content: {content}")