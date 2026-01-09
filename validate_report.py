import json
import sys

def validate_todo_report(filepath="todo_report.json"):
    try:
        with open(filepath, 'r') as f:
            data = json.load(f)
    except json.JSONDecodeError as e:
        print(f"Error: Invalid JSON format - {e}")
        return False
    except FileNotFoundError:
        print(f"Error: File {filepath} not found")
        return False

    if not isinstance(data, list):
        print("Error: Root element must be a list")
        return False

    for item in data:
        required_fields = ["title", "description", "deepLink", "filePath", "lineNumber", "confidence", "rationale", "context", "language"]
        for field in required_fields:
            if field not in item:
                print(f"Error: Missing field '{field}' in item: {item}")
                return False

        if not (1 <= item["confidence"] <= 3):
            print(f"Error: Confidence score must be between 1 and 3. Found: {item['confidence']}")
            return False

        if not isinstance(item["lineNumber"], int):
            print(f"Error: Line number must be an integer. Found: {item['lineNumber']}")
            return False

    print("Success: JSON report is valid.")
    return True

if __name__ == "__main__":
    if not validate_todo_report():
        sys.exit(1)
