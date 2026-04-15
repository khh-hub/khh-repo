import json
import os


def load_todos(filepath):
    """지정된 JSON 파일에서 할 일 목록을 불러옵니다. 파일이 없으면 빈 목록을 반환합니다."""
    if not os.path.exists(filepath):
        return []
    try:
        with open(filepath, "r", encoding="utf-8") as f:
            return json.load(f)
    except (json.JSONDecodeError, IOError):
        print("⚠️  저장 파일을 읽는 중 문제가 발생했습니다. 새로 시작합니다.")
        return []


def save_todos(todos, filepath):
    """할 일 목록을 지정된 JSON 파일에 저장합니다."""
    try:
        with open(filepath, "w", encoding="utf-8") as f:
            json.dump(todos, f, ensure_ascii=False, indent=2)
    except IOError:
        print("⚠️  파일 저장 중 문제가 발생했습니다. 다시 시도해주세요.")


def add_todo(todos, title, filepath):
    """새로운 할 일을 목록에 추가하고 저장합니다."""
    if not title.strip():
        print("⚠️  할 일 내용을 입력해주세요.")
        return todos
    todo = {"id": len(todos) + 1, "title": title.strip(), "done": False}
    todos.append(todo)
    save_todos(todos, filepath)
    print(f"✅ 추가됨: {todo['title']}")
    return todos


def list_todos(todos):
    """현재 할 일 목록을 화면에 출력합니다."""
    if not todos:
        print("📋 할 일이 없습니다.")
        return
    print("\n📋 할 일 목록")
    print("-" * 30)
    for todo in todos:
        status = "✔" if todo["done"] else "○"
        print(f"  [{todo['id']}] {status} {todo['title']}")
    print("-" * 30)


def mark_done(todos, todo_id, filepath):
    """지정한 ID의 할 일을 완료 처리하고 저장합니다."""
    try:
        todo_id = int(todo_id)
    except ValueError:
        print("⚠️  올바른 번호를 입력해주세요.")
        return todos

    for todo in todos:
        if todo["id"] == todo_id:
            if todo["done"]:
                print(f"ℹ️  이미 완료된 항목입니다: {todo['title']}")
            else:
                todo["done"] = True
                save_todos(todos, filepath)
                print(f"✔  완료 처리됨: {todo['title']}")
            return todos

    print(f"⚠️  ID {todo_id}에 해당하는 항목이 없습니다.")
    return todos


def delete_todo(todos, todo_id, filepath):
    """지정한 ID의 할 일을 목록에서 삭제하고 저장합니다."""
    try:
        todo_id = int(todo_id)
    except ValueError:
        print("⚠️  올바른 번호를 입력해주세요.")
        return todos

    for todo in todos:
        if todo["id"] == todo_id:
            todos.remove(todo)
            save_todos(todos, filepath)
            print(f"🗑️  삭제됨: {todo['title']}")
            return todos

    print(f"⚠️  ID {todo_id}에 해당하는 항목이 없습니다.")
    return todos


def print_help():
    """사용 가능한 명령어 목록을 출력합니다."""
    print("\n사용 가능한 명령어:")
    print("  add    - 할 일 추가")
    print("  list   - 목록 보기")
    print("  done   - 완료 처리")
    print("  delete - 삭제")
    print("  quit   - 종료")


def run(filepath="todos.json"):
    """앱의 메인 루프를 실행합니다."""
    print("=== Todo 관리 앱 ===")
    todos = load_todos(filepath)
    print_help()

    while True:
        try:
            command = input("\n명령어 입력> ").strip().lower()
        except (EOFError, KeyboardInterrupt):
            print("\n👋 앱을 종료합니다.")
            break

        if not command:
            continue

        if command == "add":
            try:
                title = input("할 일 내용: ")
            except (EOFError, KeyboardInterrupt):
                print("\n⚠️  입력이 취소되었습니다.")
                continue
            todos = add_todo(todos, title, filepath)

        elif command == "list":
            list_todos(todos)

        elif command == "done":
            try:
                todo_id = input("완료할 항목 번호: ")
            except (EOFError, KeyboardInterrupt):
                print("\n⚠️  입력이 취소되었습니다.")
                continue
            todos = mark_done(todos, todo_id, filepath)

        elif command == "delete":
            try:
                todo_id = input("삭제할 항목 번호: ")
            except (EOFError, KeyboardInterrupt):
                print("\n⚠️  입력이 취소되었습니다.")
                continue
            todos = delete_todo(todos, todo_id, filepath)

        elif command == "quit":
            print("👋 앱을 종료합니다.")
            break

        else:
            print("⚠️  알 수 없는 명령어입니다.")
            print_help()


if __name__ == "__main__":
    run()
