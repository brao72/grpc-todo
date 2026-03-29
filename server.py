import grpc
import concurrent.futures
import todo_pb2
import todo_pb2_grpc

class TodoServicer(todo_pb2_grpc.TodoServicer):
    def __init__(self):
        # In-memory database
        self.todos = []
        self.current_id = 1

    def createTodo(self, request, context):
        # Create a new item, assigning it an ID
        new_todo = todo_pb2.TodoItem(id=self.current_id, text=request.text)
        self.todos.append(new_todo)
        self.current_id += 1
        
        print(f"[SERVER] Created Todo: {new_todo.id} - {new_todo.text}")
        return new_todo

    def readTodo(self, request, context):
        print(f"[SERVER] Sending {len(self.todos)} items to client.")
        # Wrap our list of items into the TodoItems message
        return todo_pb2.TodoItems(items=self.todos)

def serve():
    server = grpc.server(concurrent.futures.ThreadPoolExecutor(max_workers=10))
    todo_pb2_grpc.add_TodoServicer_to_server(TodoServicer(), server)
    server.add_insecure_port('[::]:50051')
    print("Todo gRPC Server running on port 50051...")
    server.start()
    server.wait_for_termination()

if __name__ == '__main__':
    serve()
