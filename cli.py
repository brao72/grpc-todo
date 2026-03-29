import argparse
import grpc
import todo_pb2
import todo_pb2_grpc
import sys

def get_stub():
    # Helper to connect to the server
    channel = grpc.insecure_channel('localhost:50051')
    return todo_pb2_grpc.TodoStub(channel)

def create_todo(text):
    stub = get_stub()
    # Notice we don't need to pass an ID; the server handles that
    request = todo_pb2.TodoItem(text=text)
    response = stub.createTodo(request)
    print(f"✅ Successfully added: [{response.id}] {response.text}")

def list_todos():
    stub = get_stub()
    # We pass the empty 'void' message as defined in your contract
    request = todo_pb2.void()
    response = stub.readTodo(request)
    
    if not response.items:
        print("Your ToDo list is empty!")
        return

    print("\n--- Your ToDos ---")
    for item in response.items:
        print(f"{item.id} | {item.text}")
    print("------------------\n")

def main():
    parser = argparse.ArgumentParser(description="gRPC ToDo CLI")
    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    # Command: create
    create_parser = subparsers.add_parser("create", help="Create a new ToDo item")
    create_parser.add_argument("text", type=str, help="The text of the ToDo item")

    # Command: list
    subparsers.add_parser("list", help="List all ToDo items")

    args = parser.parse_args()

    if args.command == "create":
        create_todo(args.text)
    elif args.command == "list":
        list_todos()
    else:
        parser.print_help()
        sys.exit(1)

if __name__ == '__main__':
    main()
